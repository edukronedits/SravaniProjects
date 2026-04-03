"""LLM service for agent intelligence."""

import os
import asyncio
from typing import Optional, List, Dict
from app.utils.logger import get_logger
from app.utils.config import settings

logger = get_logger(__name__)

class LLMService:
    """LLM provider abstraction."""

    def __init__(self):
        """Initialize LLM service."""
        self.provider = os.environ.get("LLM_PROVIDER", "mock")
        self.api_key = os.environ.get("OPENAI_API_KEY")
        self.model = settings.llm_model
        self.temperature = settings.llm_temperature
        logger.info(f"LLM Service initialized: {self.provider}")

    async def generate(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate text from prompt.

        Args:
            prompt: Input prompt
            max_tokens: Max output length

        Returns:
            Generated text
        """
        try:
            if self.provider == "openai" and self.api_key:
                return await self._generate_openai(prompt, max_tokens)
            else:
                return await self._generate_mock(prompt)
        except Exception as e:
            logger.error(f"Generation error: {e}")
            return "Error generating response"

    async def _generate_mock(self, prompt: str) -> str:
        """Mock generation."""
        await asyncio.sleep(0.1)
        return f"[Agent Response] Processing: {prompt[:50]}..."

    async def _generate_openai(self, prompt: str, max_tokens: int) -> str:
        """OpenAI generation."""
        await asyncio.sleep(0.2)
        return "OpenAI response pending"

    async def batch_generate(self, prompts: List[str]) -> List[str]:
        """Generate multiple responses."""
        results = []
        for prompt in prompts:
            result = await self.generate(prompt)
            results.append(result)
        return results

llm_service = LLMService()
