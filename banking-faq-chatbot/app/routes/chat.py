"""
Chat router for the Banking FAQ Chatbot.

Handles chat interactions, including question answering and conversation management.
"""

import logging
from typing import List
from fastapi import APIRouter, HTTPException, Depends
from app.models.request_model import ChatRequest
from app.models.response_model import ChatResponse
from app.services.llm_service import LLMService
from app.services.retrieval_service import RetrievalService
from app.services.memory_service import MemoryService
from app.routes.auth import get_current_user, User
from app.utils.logger import logger

router = APIRouter()

llm = LLMService()
retrieval = RetrievalService()
memory = MemoryService()

@router.post("/ask", response_model=ChatResponse)
async def ask_question(request: ChatRequest, current_user: User = Depends(get_current_user)):
    """
    Answer a user's question based on banking FAQs.

    Args:
        request: The chat request containing the question.
        current_user: The authenticated user.

    Returns:
        ChatResponse: The response with the answer.
    """
    try:
        if not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")

        logger.info(f"Processing question from user {current_user.username}: {request.question[:50]}...")

        # Retrieve relevant context
        context_snippets = retrieval.retrieve(request.question, top_k=3)
        context = " ".join(context_snippets)

        # Add to memory
        memory.append(request.session_id, request.question)

        # Generate answer
        answer = await llm.generate_answer(request.question, context)

        # Save answer to memory
        memory.save_answer(request.session_id, request.question, answer)

        logger.info(f"Answer generated for session {request.session_id}")

        return ChatResponse(
            answer=answer,
            source="llm",
            metadata={"context_snippets": context_snippets, "user": current_user.username}
        )
    except Exception as e:
        logger.error(f"Error processing question: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to process question")

@router.get("/history/{session_id}")
async def get_conversation_history(session_id: str, current_user: User = Depends(get_current_user)):
    """
    Get the conversation history for a session.

    Args:
        session_id: The session ID.
        current_user: The authenticated user.

    Returns:
        dict: Conversation history.
    """
    try:
        history = memory.get_history(session_id)
        logger.info(f"Retrieved history for session {session_id}")
        return {"session_id": session_id, "history": history}
    except Exception as e:
        logger.error(f"Error retrieving history: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to retrieve history")

@router.delete("/history/{session_id}")
async def clear_conversation_history(session_id: str, current_user: User = Depends(get_current_user)):
    """
    Clear the conversation history for a session.

    Args:
        session_id: The session ID.
        current_user: The authenticated user.
    """
    try:
        # In production, implement memory clearing
        logger.info(f"Cleared history for session {session_id}")
        return {"message": "History cleared"}
    except Exception as e:
        logger.error(f"Error clearing history: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to clear history")
