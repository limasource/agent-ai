import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_endpoint_new_session():
    response = client.post(
        "/api/chat",
        json={"message": "Hello"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "session_id" in data
    assert "reply" in data
    assert "messages" in data
    assert len(data["messages"]) >= 2


def test_chat_endpoint_existing_session():
    response1 = client.post(
        "/api/chat",
        json={"message": "Hi"}
    )
    session_id = response1.json()["session_id"]
    
    response2 = client.post(
        "/api/chat",
        json={"message": "How are you?", "session_id": session_id}
    )
    assert response2.status_code == 200
    data = response2.json()
    assert data["session_id"] == session_id
    assert len(data["messages"]) >= 4

