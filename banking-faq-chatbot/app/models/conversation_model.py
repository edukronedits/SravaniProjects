"""
Conversation models for the Banking FAQ Chatbot.

Defines models for managing conversation state and history.
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ConversationEntry(BaseModel):
    """
    Model for a single conversation entry.
    """
    question: str = Field(..., description="User's question")
    answer: str = Field(..., description="System's answer")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Entry timestamp")
    metadata: Optional[dict] = Field(None, description="Additional metadata")

    class Config:
        schema_extra = {
            "example": {
                "question": "What is the interest rate?",
                "answer": "The interest rate is 5%.",
                "timestamp": "2023-01-01T12:00:00Z",
                "metadata": {"confidence": 0.9}
            }
        }

class ConversationModel(BaseModel):
    """
    Model for a complete conversation.
    """
    session_id: str = Field(..., description="Unique session identifier")
    user_id: Optional[str] = Field(None, description="User identifier")
    history: List[ConversationEntry] = Field(default_factory=list, description="List of conversation entries")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Conversation creation time")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Last update time")
    status: str = Field(default="active", description="Conversation status")

    class Config:
        schema_extra = {
            "example": {
                "session_id": "session_123",
                "user_id": "user_456",
                "history": [
                    {
                        "question": "What is APR?",
                        "answer": "APR stands for Annual Percentage Rate.",
                        "timestamp": "2023-01-01T12:00:00Z"
                    }
                ],
                "created_at": "2023-01-01T12:00:00Z",
                "updated_at": "2023-01-01T12:00:00Z",
                "status": "active"
            }
        }

    def add_entry(self, question: str, answer: str, metadata: Optional[dict] = None):
        """
        Add a new entry to the conversation.

        Args:
            question: User's question.
            answer: System's answer.
            metadata: Optional metadata.
        """
        entry = ConversationEntry(question=question, answer=answer, metadata=metadata)
        self.history.append(entry)
        self.updated_at = datetime.utcnow()

    def get_last_entry(self) -> Optional[ConversationEntry]:
        """
        Get the last conversation entry.

        Returns:
            Optional[ConversationEntry]: Last entry or None.
        """
        return self.history[-1] if self.history else None

    def get_summary(self) -> str:
        """
        Get a summary of the conversation.

        Returns:
            str: Conversation summary.
        """
        total_entries = len(self.history)
        if total_entries == 0:
            return "No conversation history."
        return f"Conversation with {total_entries} interactions, last updated {self.updated_at}."
