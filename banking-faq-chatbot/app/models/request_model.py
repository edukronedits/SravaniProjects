"""
Request models for the Banking FAQ Chatbot API.

Defines Pydantic models for incoming requests.
"""

from pydantic import BaseModel, Field
from typing import Optional

class ChatRequest(BaseModel):
    """
    Model for chat requests.
    """
    session_id: str = Field(..., description="Unique session identifier")
    question: str = Field(..., min_length=1, max_length=500, description="User's question")
    context: Optional[str] = Field(None, description="Additional context")

    class Config:
        schema_extra = {
            "example": {
                "session_id": "session_123",
                "question": "What is the interest rate on savings accounts?",
                "context": "Banking products"
            }
        }

class AuthRequest(BaseModel):
    """
    Model for authentication requests.
    """
    username: str = Field(..., min_length=1, max_length=50, description="Username")
    password: str = Field(..., min_length=1, max_length=100, description="Password")

    class Config:
        schema_extra = {
            "example": {
                "username": "user@example.com",
                "password": "securepassword"
            }
        }

class FeedbackRequest(BaseModel):
    """
    Model for user feedback.
    """
    session_id: str = Field(..., description="Session identifier")
    rating: int = Field(..., ge=1, le=5, description="Rating from 1 to 5")
    comment: Optional[str] = Field(None, max_length=500, description="Optional comment")

    class Config:
        schema_extra = {
            "example": {
                "session_id": "session_123",
                "rating": 5,
                "comment": "Very helpful response"
            }
        }
