from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import RiskSnapshot, SalesRecord
from app.services.analytics import refresh_analytics
from app.api.deps import require_api_key

router = APIRouter(prefix="/api/v1/analytics", tags=["analytics"])

@router.post("/refresh", dependencies=[Depends(require_api_key)])
def refresh(db: Session = Depends(get_db)):
    try:
        return {"risks": refresh_analytics(db)}
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@router.get("/overview")
def overview(db: Session = Depends(get_db)):
    rows = db.query(SalesRecord).all()
    risks = db.query(RiskSnapshot).all()
    return {
        "records": len(rows), "sku_count": len({r.sku for r in rows}),
        "units_sold": round(sum(r.units_sold for r in rows), 2),
        "inventory_units_latest_sum": round(sum(
            max([x.inventory_on_hand for x in rows if x.sku == sku], default=0)
            for sku in {r.sku for r in rows}), 2),
        "high_risk_skus": sum(1 for r in risks if r.risk_level == "HIGH"),
        "risk_snapshots": len(risks)
    }

@router.get("/risks")
def risks(db: Session = Depends(get_db)):
    rows = db.query(RiskSnapshot).order_by(RiskSnapshot.risk_score.desc()).all()
    return [{"sku": r.sku, "forecast_daily_demand": round(r.forecast_daily_demand, 2),
             "days_of_cover": round(r.days_of_cover, 2), "risk_score": round(r.risk_score, 1),
             "risk_level": r.risk_level, "anomaly": bool(r.anomaly),
             "explanation": __import__("json").loads(r.explanation)} for r in rows]
