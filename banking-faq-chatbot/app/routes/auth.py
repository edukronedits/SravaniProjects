"""
Authentication router for the Banking FAQ Chatbot.

Handles user authentication and token management.
"""

import logging
from datetime import datetime, timedelta
from typing import Optional
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from app.utils.logger import logger
from app.utils.config import settings

router = APIRouter()
security = HTTPBearer()

class TokenRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int

class User(BaseModel):
    username: str
    role: str

# Mock user database - in production, use a real database
MOCK_USERS = {
    "admin": {"password": "admin", "role": "admin"},
    "user": {"password": "user", "role": "user"}
}

def authenticate_user(username: str, password: str) -> Optional[User]:
    """Authenticate a user."""
    user = MOCK_USERS.get(username)
    if user and user["password"] == password:
        return User(username=username, role=user["role"])
    return None

def create_access_token(user: User) -> str:
    """Create a mock access token."""
    # In production, use JWT or similar
    return f"mock_token_{user.username}_{datetime.utcnow().isoformat()}"

@router.post("/token", response_model=TokenResponse)
async def create_token(request: TokenRequest):
    """
    Create an access token for authentication.

    Args:
        request: Token request with username and password.

    Returns:
        TokenResponse: Access token information.
    """
    user = authenticate_user(request.username, request.password)
    if not user:
        logger.warning(f"Failed login attempt for user: {request.username}")
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(user)
    logger.info(f"Token created for user: {request.username}")
    return TokenResponse(access_token=token, expires_in=3600)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:
    """Get the current authenticated user."""
    token = credentials.credentials
    # In production, decode and validate JWT
    if not token.startswith("mock_token_"):
        raise HTTPException(status_code=401, detail="Invalid token")

    username = token.split("_")[2]  # Extract username from mock token
    user = MOCK_USERS.get(username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return User(username=username, role=user["role"])

@router.get("/me", response_model=User)
async def get_me(current_user: User = Depends(get_current_user)):
    """
    Get current user information.

    Args:
        current_user: The authenticated user.

    Returns:
        User: Current user details.
    """
    return current_user

@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    """
    Logout the current user.

    Args:
        current_user: The authenticated user.
    """
    # In production, invalidate the token
    logger.info(f"User logged out: {current_user.username}")
    return {"message": "Logged out successfully"}
