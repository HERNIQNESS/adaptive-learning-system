from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch, MagicMock
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "running" in response.json()["message"]

@patch("app.routes.answers.get_pool")
@patch("app.routes.answers.get_feedback", return_value="Great job!")
def test_submit_correct_answer(mock_feedback, mock_pool):
    mock_conn = AsyncMock()
    mock_conn.execute = AsyncMock()
    mock_pool.return_value = AsyncMock()
    mock_pool.return_value.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.return_value.acquire.return_value.__aexit__ = AsyncMock(return_value=False)

    payload = {
        "student_id": 1,
        "topic": "Python",
        "question": "What is a list?",
        "student_answer": "a mutable sequence",
        "correct_answer": "a mutable sequence",
        "time_taken_seconds": 10,
    }
    response = client.post("/submit-answer", json=payload)
    assert response.status_code == 200
    assert response.json()["is_correct"] is True
