import pandas as pd
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.database import Base
from app.db.models import (
    SalesRecord,
    DataQualityReport,
    RiskSnapshot,
    ActionProposal,
)
from app.services import ingestion, analytics, actions


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine)
    session = TestingSession()

    yield session

    session.close()
    Base.metadata.drop_all(engine)
    engine.dispose()


def add_risk(db, sku="SKU-TEST", daily=10, cover=3, lead=5):
    risk = RiskSnapshot(
        sku=sku,
        forecast_daily_demand=daily,
        days_of_cover=cover,
        supplier_lead_days=lead,
        risk_score=60,
        risk_level="HIGH",
        anomaly=0,
        explanation="Test risk",
    )
    db.add(risk)
    db.commit()
    db.refresh(risk)
    return risk


def test_ingest_csv_aggregates_duplicates_and_rejects_invalid_rows(db):
    csv_data = (
        "date,sku,units_sold,inventory_on_hand,unit_price,"
        "supplier_lead_days,promotion,category\n"
        "2024-01-01,SKU-A,5,100,10,3,0,Food\n"
        "2024-01-01,SKU-A,7,80,20,5,1,Food\n"
        "2024-01-02,SKU-B,-2,50,10,3,0,Food\n"
    ).encode("utf-8")

    report = ingestion.ingest_csv(csv_data, db)

    assert report["input_rows"] == 3
    assert report["accepted_rows"] == 1
    assert report["rejected_rows"] == 1
    assert report["duplicate_groups_aggregated"] == 1

    records = db.query(SalesRecord).all()
    assert len(records) == 1
    assert records[0].sku == "SKU-A"
    assert records[0].units_sold == 12
    assert records[0].inventory_on_hand == 80
    assert records[0].unit_price == 15
    assert records[0].supplier_lead_days == 5
    assert records[0].promotion == 1

    quality = db.query(DataQualityReport).one()
    assert quality.accepted_rows == 1
    assert quality.rejected_rows == 1


def test_ingest_csv_rejects_unreadable_content(db):
    with pytest.raises(ValueError, match="Unable to parse CSV"):
        ingestion.ingest_csv(b"\xff\xfe\xfa", db)


def test_ingest_csv_rejects_missing_columns(db):
    csv_data = b"sku,units_sold\nSKU-A,10\n"

    with pytest.raises(ValueError, match="Missing required columns"):
        ingestion.ingest_csv(csv_data, db)


def test_load_sales_frame_returns_empty_dataframe(db):
    result = ingestion.load_sales_frame(db)

    assert isinstance(result, pd.DataFrame)
    assert result.empty


def test_load_sales_frame_returns_database_records(db):
    db.add(SalesRecord(
        date="2024-01-01",
        sku="SKU-A",
        units_sold=10,
        inventory_on_hand=100,
        unit_price=20,
        supplier_lead_days=5,
        promotion=0,
        category="Food",
    ))
    db.commit()

    result = ingestion.load_sales_frame(db)

    assert len(result) == 1
    assert result.iloc[0]["sku"] == "SKU-A"
    assert result.iloc[0]["units_sold"] == 10
    assert result.iloc[0]["category"] == "Food"


def test_propose_replenishment_requires_risk_snapshot(db):
    with pytest.raises(ValueError, match="No risk snapshot found"):
        actions.propose_replenishment(db, "UNKNOWN")


def test_propose_replenishment_creates_proposal(db):
    add_risk(db, daily=10, cover=3, lead=5)

    proposal = actions.propose_replenishment(db, "SKU-TEST")

    assert proposal.sku == "SKU-TEST"
    assert proposal.recommended_units == 90
    assert proposal.status == "PENDING"
    assert "requires human review" in proposal.rationale


def test_decide_action_rejects_unknown_proposal(db):
    with pytest.raises(ValueError, match="Proposal not found"):
        actions.decide_action(db, 999, "APPROVED", "admin", "Test")


def test_decide_action_rejects_non_pending_proposal(db):
    proposal = ActionProposal(
        sku="SKU-A",
        recommended_units=20,
        rationale="Test",
        status="APPROVED",
    )
    db.add(proposal)
    db.commit()

    with pytest.raises(ValueError, match="Only pending proposals"):
        actions.decide_action(
            db, proposal.id, "REJECTED", "admin", "Test"
        )


def test_decide_action_rejects_invalid_decision(db):
    proposal = ActionProposal(
        sku="SKU-A",
        recommended_units=20,
        rationale="Test",
        status="PENDING",
    )
    db.add(proposal)
    db.commit()

    with pytest.raises(ValueError, match="Decision must be"):
        actions.decide_action(
            db, proposal.id, "CANCELLED", "admin", "Test"
        )


@pytest.mark.parametrize("decision", ["APPROVED", "REJECTED"])
def test_decide_action_records_decision(db, decision):
    proposal = ActionProposal(
        sku="SKU-A",
        recommended_units=20,
        rationale="Test",
        status="PENDING",
    )
    db.add(proposal)
    db.commit()

    result = actions.decide_action(
        db, proposal.id, decision, "admin", "Reviewed"
    )

    assert result.status == decision
    assert result.decided_by == "admin"
    assert result.decision_note == "Reviewed"
    assert result.decided_at is not None


def test_refresh_analytics_rejects_empty_data(db, monkeypatch):
    monkeypatch.setattr(
        analytics, "load_sales_frame", lambda session: pd.DataFrame()
    )

    with pytest.raises(ValueError, match="Ingest sales data"):
        analytics.refresh_analytics(db)


def test_refresh_analytics_creates_risk_snapshots(db, monkeypatch):
    df = pd.DataFrame({
        "date": pd.date_range("2024-01-01", periods=10),
        "sku": ["SKU-A"] * 10,
        "units_sold": [10, 12, 11, 13, 10, 12, 11, 14, 10, 12],
        "inventory_on_hand": [100] * 10,
        "unit_price": [20.0] * 10,
        "supplier_lead_days": [5] * 10,
        "promotion": [0] * 10,
    })

    monkeypatch.setattr(
        analytics, "load_sales_frame", lambda session: df.copy()
    )
    monkeypatch.setattr(
        analytics,
        "detect_anomalies",
        lambda frame: pd.Series([0] * len(frame), index=frame.index),
    )
    monkeypatch.setattr(analytics, "load_model", lambda: None)
    monkeypatch.setattr(
        analytics, "forecast_sku", lambda group, model, horizon: 10.0
    )

    results = analytics.refresh_analytics(db)

    assert len(results) == 1
    assert results[0]["sku"] == "SKU-A"
    assert results[0]["forecast_daily_demand"] == 10.0
    assert results[0]["days_of_cover"] == 10.0
    assert results[0]["risk_level"] in {"LOW", "MEDIUM", "HIGH"}

    snapshots = db.query(RiskSnapshot).all()
    assert len(snapshots) == 1
    assert snapshots[0].sku == "SKU-A"


def test_refresh_analytics_replaces_old_snapshots(db, monkeypatch):
    add_risk(db, sku="OLD-SKU")

    df = pd.DataFrame({
        "date": pd.date_range("2024-01-01", periods=10),
        "sku": ["NEW-SKU"] * 10,
        "units_sold": [10] * 10,
        "inventory_on_hand": [100] * 10,
        "unit_price": [20.0] * 10,
        "supplier_lead_days": [5] * 10,
        "promotion": [0] * 10,
    })

    monkeypatch.setattr(
        analytics, "load_sales_frame", lambda session: df.copy()
    )
    monkeypatch.setattr(
        analytics,
        "detect_anomalies",
        lambda frame: pd.Series([0] * len(frame), index=frame.index),
    )
    monkeypatch.setattr(analytics, "load_model", lambda: None)
    monkeypatch.setattr(
        analytics, "forecast_sku", lambda group, model, horizon: 10.0
    )

    analytics.refresh_analytics(db)

    snapshots = db.query(RiskSnapshot).all()
    assert len(snapshots) == 1
    assert snapshots[0].sku == "NEW-SKU"
