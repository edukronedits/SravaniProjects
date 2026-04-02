from app.services.llm_service import LLMService
from app.services.retrieval_service import RetrievalService
from app.services.memory_service import MemoryService

class ChatbotAgent:
    def __init__(self):
        self.llm = LLMService()
        self.retrieval = RetrievalService()
        self.memory = MemoryService()

    async def handle_query(self, session_id: str, query: str):
        context = self.retrieval.retrieve(query)
        self.memory.append(session_id, query)
        answer = await self.llm.generate_answer(query, context)
        self.memory.save_answer(session_id, query, answer)
        return answer
