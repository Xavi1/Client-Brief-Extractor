from typing import Protocol


class TextGenerationProvider(Protocol):

    async def generate(self, prompt: str) -> str:
        ...