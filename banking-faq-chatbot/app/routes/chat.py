from fastapi import APIRouter, HTTPException
    from app.models.request_model import ChatRequest
    from app.models.response_model import ChatResponse
    from app.services.llm_service import LLMService
    from app.services.retrieval_service import RetrievalService
    from app.services.memory_service import MemoryService

    router = APIRouter()

    llm = LLMService()
    retrieval = RetrievalService()
    memory = MemoryService()

    @router.post('/ask', response_model=ChatResponse)
    async def ask_question(request: ChatRequest):
        if not request.question.strip():
            raise HTTPException(status_code=400, detail='Question text required')

        context_snippets = retrieval.retrieve(request.question, top_k=3)
        memory.append(request.session_id, request.question)
        answer = await llm.generate_answer(request.question, ' 
'.join(context_snippets))
        memory.save_answer(request.session_id, request.question, answer)

        return ChatResponse(
            answer=answer,
            source='llm',
            metadata={'context': context_snippets}
        )
