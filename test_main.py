import os
from types import SimpleNamespace
from unittest.mock import Mock

from fastapi.testclient import TestClient

os.environ.setdefault("OPENAI_API_KEY", "test-key")

import main


client = TestClient(main.app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "AI Application is running"}


def test_ask_question(monkeypatch):
    create = Mock(
        return_value=SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="A test answer")
                )
            ]
        )
    )
    monkeypatch.setattr(main.client.chat.completions, "create", create)

    response = client.post("/ask", json={"question": "Test question"})

    assert response.status_code == 200
    assert response.json() == {
        "question": "Test question",
        "answer": "A test answer",
    }
