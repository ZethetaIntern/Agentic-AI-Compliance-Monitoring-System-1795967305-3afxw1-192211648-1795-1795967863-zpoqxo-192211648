from typing import Protocol


class LLMProvider(Protocol):
    @property
    def available(self) -> bool: ...
    async def generate_json(self, system: str, prompt: str, schema: dict) -> dict: ...
