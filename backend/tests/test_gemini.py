import asyncio
import json
from types import SimpleNamespace

import pytest

from app.core.config import Settings
from app.llm.providers.gemini import GeminiProvider, GeminiProviderError


class FakeUsage:
    def model_dump(self, exclude_none=True):
        return {"prompt_token_count": 12, "candidates_token_count": 4}


class FakeAPIError(Exception):
    def __init__(self, code):
        super().__init__("synthetic provider failure")
        self.code = code


def configured_settings(**overrides):
    return Settings(
        gemini_api_key="synthetic-test-key",
        gemini_model="synthetic-test-model",
        llm_timeout_seconds=2,
        llm_max_retries=0,
        **overrides,
    )


def test_gemini_provider_success_uses_configured_model_and_structured_schema(monkeypatch):
    response_text = json.dumps({"status": "ok"})
    calls = []

    class FakeModels:
        def generate_content(self, **kwargs):
            calls.append(kwargs)
            return SimpleNamespace(text=response_text, usage_metadata=FakeUsage())

    class FakeClient:
        def __init__(self, api_key):
            assert api_key == "synthetic-test-key"
            self.models = FakeModels()

    monkeypatch.setattr("app.llm.providers.gemini.get_settings", lambda: configured_settings())
    monkeypatch.setattr("app.llm.providers.gemini.genai.Client", FakeClient)
    provider = GeminiProvider()

    result = asyncio.run(provider.generate_json("system", "synthetic prompt", {"type": "OBJECT"}))

    assert provider.available is True
    assert result["status"] == "ok"
    assert result["_token_usage"]["prompt_token_count"] == 12
    assert calls[0]["model"] == "synthetic-test-model"
    assert calls[0]["config"].response_mime_type == "application/json"


@pytest.mark.parametrize(
    ("provider_error", "expected_code"),
    [
        (FakeAPIError(401), "AUTHENTICATION_FAILED"),
        (FakeAPIError(429), "QUOTA_LIMIT"),
        (TimeoutError(), "TIMEOUT"),
    ],
)
def test_gemini_provider_failures_are_sanitized(monkeypatch, provider_error, expected_code):
    class FakeModels:
        def generate_content(self, **kwargs):
            raise provider_error

    class FakeClient:
        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr("app.llm.providers.gemini.get_settings", lambda: configured_settings())
    monkeypatch.setattr("app.llm.providers.gemini.genai.Client", FakeClient)
    provider = GeminiProvider()

    with pytest.raises(GeminiProviderError) as caught:
        asyncio.run(provider.generate_json("system", "synthetic prompt", {"type": "OBJECT"}))

    assert caught.value.code == expected_code
    assert "synthetic-test-key" not in str(caught.value)


def test_gemini_provider_missing_key_and_connectivity_check(monkeypatch):
    monkeypatch.setattr(
        "app.llm.providers.gemini.get_settings",
        lambda: Settings(gemini_api_key="", llm_max_retries=0),
    )
    provider = GeminiProvider()
    assert provider.available is False
    with pytest.raises(GeminiProviderError, match="NOT_CONFIGURED"):
        asyncio.run(provider.check_connectivity())
