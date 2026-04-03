"""
Chatbot Agent for handling user interactions.

Orchestrates the conversation flow using various services.
"""

import logging
from typing import Optional
from app.services.llm_service import LLMService
from app.services.retrieval_service import RetrievalService
from app.services.memory_service import MemoryService
from app.services.prompt_service import PromptService
from app.agents.guardrail_agent import GuardrailAgent
from app.utils.logger import logger

class ChatbotAgent:
    """
    Agent responsible for managing chatbot conversations.
    """

    def __init__(self):
        self.llm = LLMService()
        self.retrieval = RetrievalService()
        self.memory = MemoryService()
        self.prompt_service = PromptService()
        self.guardrail = GuardrailAgent()

    async def handle_query(self, session_id: str, query: str) -> Optional[str]:
        """
        Handle a user query and return a response.

        Args:
            session_id: The conversation session ID.
            query: The user's query.

        Returns:
            Optional[str]: The response, or None if blocked.
        """
        try:
            logger.info(f"Handling query for session {session_id}: {query[:50]}...")

            # Retrieve context
            context_snippets = self.retrieval.retrieve(query, top_k=3)
            context = " ".join(context_snippets)

            # Format prompt
            prompt = self.prompt_service.format_faq_prompt(query, context)

            # Generate answer
            answer = await self.llm.generate_answer(query, context)

            # Check guardrails
            if not self.guardrail.evaluate(answer):
                logger.warning(f"Response blocked by guardrails for session {session_id}")
                return "I'm sorry, I cannot provide an answer to that question."

            # Store in memory
            self.memory.append(session_id, query)
            self.memory.save_answer(session_id, query, answer)

            logger.info(f"Query handled successfully for session {session_id}")
            return answer

        except Exception as e:
            logger.error(f"Error handling query: {e}", exc_info=True)
            return "I'm sorry, I encountered an error while processing your question."

    def get_conversation_summary(self, session_id: str) -> str:
        """
        Get a summary of the conversation for a session.

        Args:
            session_id: The session ID.

        Returns:
            str: Conversation summary.
        """
        try:
            history = self.memory.get_history(session_id)
            if not history:
                return "No conversation history found."

            summary = f"Conversation with {len(history)} interactions."
            logger.debug(f"Generated summary for session {session_id}")
            return summary
        except Exception as e:
            logger.error(f"Error generating summary: {e}", exc_info=True)
            return "Error retrieving conversation summary."

    def clear_session(self, session_id: str) -> bool:
        """
        Clear the conversation history for a session.

        Args:
            session_id: The session ID.

        Returns:
            bool: True if cleared successfully.
        """
        try:
            self.memory.clear_history(session_id)
            logger.info(f"Cleared session {session_id}")
            return True
        except Exception as e:
            logger.error(f"Error clearing session: {e}", exc_info=True)
            return False
