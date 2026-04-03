"""
API tests for the Banking FAQ Chatbot.

Tests the FastAPI endpoints and their responses.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data

def test_detailed_health_check():
    """Test the detailed health check endpoint."""
    response = client.get("/health/detailed")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "components" in data

def test_root_endpoint():
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data

def test_chat_ask_valid_request():
    """Test the chat ask endpoint with valid request."""
    payload = {
        "session_id": "test_session_123",
        "question": "What is the interest rate?"
    }
    response = client.post("/chat/ask", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "source" in data
    assert "metadata" in data

def test_chat_ask_empty_question():
    """Test the chat ask endpoint with empty question."""
    payload = {
        "session_id": "test_session_123",
        "question": ""
    }
    response = client.post("/chat/ask", json=payload)
    assert response.status_code == 400

def test_chat_history():
    """Test getting conversation history."""
    # First, create some history
    payload = {
        "session_id": "test_session_history",
        "question": "What is APR?"
    }
    client.post("/chat/ask", json=payload)

    # Then get history
    response = client.get("/chat/history/test_session_history")
    assert response.status_code == 200
    data = response.json()
    assert data["session_id"] == "test_session_history"
    assert "history" in data

def test_auth_token_valid():
    """Test token creation with valid credentials."""
    payload = {
        "username": "admin",
        "password": "admin"
    }
    response = client.post("/auth/token", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_auth_token_invalid():
    """Test token creation with invalid credentials."""
    payload = {
        "username": "admin",
        "password": "wrong"
    }
    response = client.post("/auth/token", json=payload)
    assert response.status_code == 401

def test_metrics_endpoint():
    """Test the metrics endpoint."""
    response = client.get("/health/metrics")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)

@pytest.fixture
def auth_token():
    """Fixture to get an auth token."""
    payload = {
        "username": "admin",
        "password": "admin"
    }
    response = client.post("/auth/token", json=payload)
    return response.json()["access_token"]

def test_protected_endpoint(auth_token):
    """Test accessing a protected endpoint."""
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get("/auth/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "admin"
