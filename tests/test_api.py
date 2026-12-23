import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_document_history():
    response = client.get("/api/documents")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_summary_history():
    response = client.get("/api/summaries")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_document_not_found():
    response = client.get("/api/documents/999999")
    assert response.status_code == 404