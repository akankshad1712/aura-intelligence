
import pytest
import pandas as pd

from types import SimpleNamespace
from fastapi.testclient import TestClient

from app.main import app
import app.api.routes.actions as actions_routes
import app.api.routes.analytics as analytics_routes
import app.api.routes.knowledge as knowledge_routes
import app.api.routes.models as models_routes


client = TestClient(app)


def auth_headers():
    from app.core.config import settings
    return {"X-API-Key": settings.aura_api_key}


# ACTIONS API

def test_actions_list():
    response = client.get("/api/v1/actions")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_actions_propose_without_risk():
    response = client.post(
        "/api/v1/actions/propose",
        params={"sku": "UNKNOWN"},
        headers=auth_headers()
    )
    assert response.status_code == 400


def test_actions_decision_missing_proposal():
    response = client.post(
        "/api/v1/actions/999999/decision",
        json={"decision": "APPROVED", "actor": "Tester", "note": "Test"},
        headers=auth_headers()
    )
    assert response.status_code == 400


def test_actions_propose_success(monkeypatch):
    proposal = SimpleNamespace(
        id=101,
        sku="SKU-A",
        recommended_units=25,
        rationale="Test recommendation",
        status="PENDING"
    )

    monkeypatch.setattr(
        actions_routes,
        "propose_replenishment",
        lambda db, sku: proposal
    )

    response = client.post(
        "/api/v1/actions/propose",
        params={"sku": "SKU-A"},
        headers=auth_headers()
    )

    assert response.status_code == 200
    assert response.json()["recommended_units"] == 25


def test_actions_decision_success(monkeypatch):
    proposal = SimpleNamespace(
        id=101,
        status="APPROVED",
        decided_by="Tester"
    )

    monkeypatch.setattr(
        actions_routes,
        "decide_action",
        lambda db, proposal_id, decision, actor, note: proposal
    )

    response = client.post(
        "/api/v1/actions/101/decision",
        json={
            "decision": "approved",
            "actor": "Tester",
            "note": "Approved"
        },
        headers=auth_headers()
    )

    assert response.status_code == 200
    assert response.json()["status"] == "APPROVED"


# ANALYTICS API

def test_analytics_refresh_without_data():
    response = client.post(
        "/api/v1/analytics/refresh",
        headers=auth_headers()
    )
    assert response.status_code in (200, 400)


def test_analytics_refresh_value_error(monkeypatch):
    def raise_error(db):
        raise ValueError("No sales data available")

    monkeypatch.setattr(
        analytics_routes,
        "refresh_analytics",
        raise_error
    )

    response = client.post(
        "/api/v1/analytics/refresh",
        headers=auth_headers()
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "No sales data available"


def test_analytics_overview():
    response = client.get("/api/v1/analytics/overview")
    assert response.status_code == 200

    data = response.json()
    assert "records" in data
    assert "sku_count" in data
    assert "risk_snapshots" in data


def test_analytics_risks():
    response = client.get("/api/v1/analytics/risks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


# DATA API

def test_data_quality():
    response = client.get("/api/v1/data/quality")
    assert response.status_code == 200
    assert isinstance(response.json(), dict)


def test_data_ingest_rejects_non_csv():
    response = client.post(
        "/api/v1/data/ingest",
        files={"file": ("notes.txt", b"hello", "text/plain")},
        headers=auth_headers()
    )
    assert response.status_code == 400


def test_data_ingest_invalid_csv():
    response = client.post(
        "/api/v1/data/ingest",
        files={
            "file": (
                "data.csv",
                b"not,a,valid,schema\n1,2,3,4",
                "text/csv"
            )
        },
        headers=auth_headers()
    )
    assert response.status_code == 422


# KNOWLEDGE API

def test_knowledge_ingest_rejects_unsupported_file():
    response = client.post(
        "/api/v1/knowledge/ingest",
        files={"file": ("notes.pdf", b"sample", "application/pdf")},
        headers=auth_headers()
    )
    assert response.status_code == 400


def test_knowledge_ingest_rejects_large_file():
    response = client.post(
        "/api/v1/knowledge/ingest",
        files={
            "file": (
                "large.txt",
                b"x" * 2_000_001,
                "text/plain"
            )
        },
        headers=auth_headers()
    )
    assert response.status_code == 413


def test_knowledge_ingest_success(monkeypatch, tmp_path):
    monkeypatch.setattr(
        knowledge_routes.settings,
        "knowledge_dir",
        str(tmp_path)
    )

    response = client.post(
        "/api/v1/knowledge/ingest",
        files={
            "file": (
                "guide.txt",
                b"Inventory guide",
                "text/plain"
            )
        },
        headers=auth_headers()
    )

    assert response.status_code == 200
    assert response.json()["stored"] == "guide.txt"
    assert (tmp_path / "guide.txt").read_bytes() == b"Inventory guide"


def test_knowledge_ask_validation():
    response = client.post(
        "/api/v1/knowledge/ask",
        json={"question": "Hi"}
    )
    assert response.status_code == 422


def test_knowledge_ask_valid_question():
    response = client.post(
        "/api/v1/knowledge/ask",
        json={"question": "What is the inventory risk?"}
    )
    assert response.status_code == 200


# MODELS API

def test_model_status():
    response = client.get("/api/v1/models/status")
    assert response.status_code == 200
    assert "trained" in response.json()


def test_model_train_without_data():
    response = client.post(
        "/api/v1/models/train",
        headers=auth_headers()
    )
    assert response.status_code in (200, 400, 422)


def test_model_train_empty_data(monkeypatch):
    monkeypatch.setattr(
        models_routes,
        "load_sales_frame",
        lambda db: pd.DataFrame()
    )

    response = client.post(
        "/api/v1/models/train",
        headers=auth_headers()
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Ingest data first."


def test_model_train_value_error(monkeypatch):
    monkeypatch.setattr(
        models_routes,
        "load_sales_frame",
        lambda db: pd.DataFrame({"sku": ["A"]})
    )

    def raise_error(df):
        raise ValueError("Not enough training data")

    monkeypatch.setattr(
        models_routes,
        "train_model",
        raise_error
    )

    response = client.post(
        "/api/v1/models/train",
        headers=auth_headers()
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Not enough training data"
