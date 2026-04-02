import asyncio
from app.services.llm_service import LLMService

def test_llm_service():
    s = LLMService()
    answer = asyncio.get_event_loop().run_until_complete(s.generate_answer('what is apr?', 'context'))
    assert 'Answer for' in answer
