"""
Response models for the Banking FAQ Chatbot API.

Defines Pydantic models for outgoing responses.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class ChatResponse(BaseModel):
    """
    Model for chat responses.
    """
    answer: str = Field(..., description="Generated answer")
    source: str = Field(..., description="Source of the answer")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Response timestamp")

    class Config:
        schema_extra = {
            "example": {
                "answer": "The interest rate on savings accounts varies...",
                "source": "llm",
                "metadata": {"confidence": 0.95},
                "timestamp": "2023-01-01T12:00:00Z"
            }
        }

class HealthResponse(BaseModel):
    """
    Model for health check responses.
    """
    status: str = Field(..., description="Health status")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Check timestamp")
    components: Optional[Dict[str, str]] = Field(None, description="Component statuses")

    class Config:
        schema_extra = {
            "example": {
                "status": "healthy",
                "timestamp": "2023-01-01T12:00:00Z",
                "components": {"llm": "healthy", "db": "healthy"}
            }
        }

class HistoryResponse(BaseModel):
    """
    Model for conversation history responses.
    """
    session_id: str = Field(..., description="Session identifier")
    history: List[Dict[str, Any]] = Field(..., description="Conversation history")
    total_interactions: int = Field(..., description="Total number of interactions")

    class Config:
        schema_extra = {
            "example": {
                "session_id": "session_123",
                "history": [
                    {"question": "What is APR?", "answer": "APR stands for...", "timestamp": "2023-01-01T12:00:00Z"}
                ],
                "total_interactions": 1
            }
        }
