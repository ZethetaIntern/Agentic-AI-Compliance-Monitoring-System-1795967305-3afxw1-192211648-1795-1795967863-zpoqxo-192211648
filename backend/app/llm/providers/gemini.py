import asyncio
import json

from google import genai
from google.genai import types

from app.core.config import get_settings


class GeminiProviderError(RuntimeError):
    """Sanitized provider failure that never includes request or credential data."""

    def __init__(self, code: str, retryable: bool = False):
        super().__init__(code)
        self.code = code
        self.retryable = retryable


def _provider_error(exc: Exception) -> GeminiProviderError:
    if isinstance(exc, (TimeoutError, asyncio.TimeoutError)):
        return GeminiProviderError("TIMEOUT", retryable=True)
    if isinstance(exc, json.JSONDecodeError):
        return GeminiProviderError("INVALID_RESPONSE")

    status = getattr(exc, "status_code", None) or getattr(exc, "code", None)
    try:
        status = int(status)
    except (TypeError, ValueError):
        status = None
    message = str(exc).lower()
    if status == 429 or "quota" in message or "rate limit" in message:
        return GeminiProviderError("QUOTA_LIMIT")
    if status in {401, 403} or "api key" in message or "unauthorized" in message:
        return GeminiProviderError("AUTHENTICATION_FAILED")
    if status in {408, 500, 502, 503, 504}:
        return GeminiProviderError("PROVIDER_UNAVAILABLE", retryable=True)
    return GeminiProviderError("PROVIDER_ERROR")


class GeminiProvider:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.client = (
            genai.Client(api_key=self.settings.gemini_api_key)
            if self.settings.llm_available
            else None
        )

    @property
    def available(self) -> bool:
        return self.client is not None

    async def generate_json(self, system: str, prompt: str, schema: dict) -> dict:
        if self.client is None:
            raise GeminiProviderError("NOT_CONFIGURED")
        for attempt in range(self.settings.llm_max_retries + 1):
            try:
                response = await asyncio.wait_for(
                    asyncio.to_thread(
                        self.client.models.generate_content,
                        model=self.settings.gemini_model,
                        contents=f"{system}\n\n{prompt}",
                        config=types.GenerateContentConfig(
                            response_mime_type="application/json", response_schema=schema
                        ),
                    ),
                    timeout=self.settings.llm_timeout_seconds,
                )
                result = json.loads(response.text or "{}")
                usage = getattr(response, "usage_metadata", None)
                if usage is not None:
                    result["_token_usage"] = usage.model_dump(exclude_none=True)
                return result
            except Exception as exc:  # noqa: BLE001 - provider SDK exposes heterogeneous API failures
                error = _provider_error(exc)
                if not error.retryable or attempt >= self.settings.llm_max_retries:
                    raise error from None
                await asyncio.sleep(min(2**attempt, 8))

    async def check_connectivity(self) -> None:
        """Make a minimal, fixed health request; never include case/customer data."""
        schema = {
            "type": "OBJECT",
            "properties": {"status": {"type": "STRING"}},
            "required": ["status"],
        }
        result = await self.generate_json(
            "Return only the requested health-check JSON.",
            'Return {"status":"ok"}.',
            schema,
        )
        if result.get("status") != "ok":
            raise GeminiProviderError("INVALID_RESPONSE")
