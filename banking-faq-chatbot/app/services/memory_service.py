"""
Memory Service for managing conversation history.

Stores and retrieves conversation history for each session.
"""

import logging
from collections import defaultdict
from typing import List, Dict, Any
from app.utils.logger import logger

class MemoryService:
    """
    Service for managing conversation memory across sessions.
    """

    def __init__(self, max_history: int = 50):
        self._store: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self.max_history = max_history

    def append(self, session_id: str, question: str):
        """
        Append a question to the conversation history.

        Args:
            session_id: The session identifier.
            question: The user's question.
        """
        try:
            entry = {"question": question, "timestamp": "2023-01-01T00:00:00Z"}
            self._store[session_id].append(entry)

            # Limit history size
            if len(self._store[session_id]) > self.max_history:
                self._store[session_id] = self._store[session_id][-self.max_history:]

            logger.debug(f"Appended question to session {session_id}")
        except Exception as e:
            logger.error(f"Error appending to memory: {e}", exc_info=True)

    def save_answer(self, session_id: str, question: str, answer: str):
        """
        Save the answer corresponding to a question.

        Args:
            session_id: The session identifier.
            question: The original question.
            answer: The generated answer.
        """
        try:
            # Find the last entry for this session
            if self._store[session_id]:
                self._store[session_id][-1]["answer"] = answer
                logger.debug(f"Saved answer for session {session_id}")
        except Exception as e:
            logger.error(f"Error saving answer: {e}", exc_info=True)

    def get_history(self, session_id: str) -> List[Dict[str, Any]]:
        """
        Get the conversation history for a session.

        Args:
            session_id: The session identifier.

        Returns:
            List[Dict[str, Any]]: The conversation history.
        """
        try:
            history = self._store.get(session_id, [])
            logger.debug(f"Retrieved history for session {session_id}: {len(history)} entries")
            return history
        except Exception as e:
            logger.error(f"Error retrieving history: {e}", exc_info=True)
            return []

    def clear_history(self, session_id: str):
        """
        Clear the conversation history for a session.

        Args:
            session_id: The session identifier.
        """
        try:
            self._store[session_id] = []
            logger.info(f"Cleared history for session {session_id}")
        except Exception as e:
            logger.error(f"Error clearing history: {e}", exc_info=True)

    def get_session_count(self) -> int:
        """
        Get the number of active sessions.

        Returns:
            int: Number of sessions with history.
        """
        return len(self._store)

    def get_total_interactions(self) -> int:
        """
        Get the total number of interactions across all sessions.

        Returns:
            int: Total interactions.
        """
        return sum(len(history) for history in self._store.values())
