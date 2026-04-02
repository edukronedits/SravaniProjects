import os, asyncio
    from typing import Optional

    class LLMService:
        def __init__(self):
            self._session = None
            self.provider = 'mock'
            self.api_key = os.environ.get('OPENAI_API_KEY')

        async def generate_answer(self, question: str, context: str) -> str:
            if self.api_key:
                # placeholder for real API call
                await asyncio.sleep(0.2)
                return f'[LLM] Based on provided context: {context[:300]}
Answer: {question}
(Generated)' 
            await asyncio.sleep(0.05)
            return f'[StubLLM] Answer for: {question}
Context: {context[:300]}'

        async def close(self):
            pass
