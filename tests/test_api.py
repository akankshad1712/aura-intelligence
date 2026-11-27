from fastapi.testclient import TestClient
from app.main import app

def test_health():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_write_endpoint_requires_key():
    client = TestClient(app)
    response = client.post("/api/v1/models/train")
    assert response.status_code == 401
