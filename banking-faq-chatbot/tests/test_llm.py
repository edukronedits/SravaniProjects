"""
LLM service tests for the Banking FAQ Chatbot.

Tests the LLM service functionality.
"""

import pytest
import asyncio
from unittest.mock import patch, AsyncMock
from app.services.llm_service import LLMService

@pytest.fixture
def llm_service():
    """Fixture for LLM service."""
    return LLMService()

@pytest.mark.asyncio
async def test_generate_answer_mock(llm_service):
    """Test generating an answer with mock LLM."""
    question = "What is interest?"
    context = "Interest is the cost of borrowing money."

    answer = await llm_service.generate_answer(question, context)

    assert "Answer for" in answer
    assert question in answer

@pytest.mark.asyncio
async def test_generate_answer_with_api_key(llm_service):
    """Test generating an answer when API key is set."""
    llm_service.api_key = "test_key"
    question = "What is APR?"
    context = "APR is Annual Percentage Rate."

    answer = await llm_service.generate_answer(question, context)

    assert "[LLM]" in answer

def test_validate_response_valid(llm_service):
    """Test validating a valid response."""
    response = "This is a valid banking answer."
    assert llm_service.validate_response(response) == True

def test_validate_response_invalid(llm_service):
    """Test validating an invalid response."""
    response = "This contains hack information."
    assert llm_service.validate_response(response) == False

def test_validate_response_too_long(llm_service):
    """Test validating a response that's too long."""
    response = "A" * 2000
    assert llm_service.validate_response(response) == False

def test_validate_response_too_short(llm_service):
    """Test validating a response that's too short."""
    response = "Hi"
    assert llm_service.validate_response(response) == False

@pytest.mark.asyncio
async def test_close_service(llm_service):
    """Test closing the LLM service."""
    await llm_service.close()
    # Should not raise any exceptions

def test_service_initialization():
    """Test LLM service initialization."""
    service = LLMService()
    assert service.api_key is None
    assert service.model == "openai-gpt-4"
    assert service.max_tokens == 500
    assert service.temperature == 0.7
