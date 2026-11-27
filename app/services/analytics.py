import json
import numpy as np
from sqlalchemy.orm import Session
from app.db.models import RiskSnapshot
from app.services.ingestion import load_sales_frame
from app.ml.forecasting import load_model, forecast_sku
from app.ml.anomaly import detect_anomalies

def refresh_analytics(db: Session):
    df = load_sales_frame(db)
    if df.empty:
        raise ValueError("Ingest sales data before refreshing analytics.")
    df["date"] = __import__("pandas").to_datetime(df["date"])
    anomaly_labels = detect_anomalies(df)
    df["anomaly"] = anomaly_labels
    model = load_model()
    db.query(RiskSnapshot).delete()
    results = []
    for sku, group in df.groupby("sku"):
        group = group.sort_values("date")
        daily = forecast_sku(group, model, 7)
        latest = group.iloc[-1]
        lead = max(float(latest["supplier_lead_days"]), 1.0)
        stock = float(latest["inventory_on_hand"])
        demand_during_lead = daily * lead
        cover = stock / max(daily, 0.1)
        shortage = max(demand_during_lead - stock, 0.0)
        shortage_ratio = shortage / max(demand_during_lead, 1.0)
        recent_anomaly = int(group["anomaly"].tail(7).max())
        variability = float(group["units_sold"].tail(28).std() or 0.0)
        variability_factor = min(variability / max(daily, 1.0), 1.0)
        score = min(100.0, 60 * shortage_ratio + 25 * min(lead / 30, 1) + 10 * variability_factor + 5 * recent_anomaly)
        level = "HIGH" if score >= 65 else "MEDIUM" if score >= 35 else "LOW"
        reasons = [
            f"Estimated {daily:.2f} units/day over the next 7 days",
            f"Current stock covers approximately {cover:.1f} days",
            f"Supplier lead time is {lead:.0f} days",
            f"Recent anomaly flag: {'yes' if recent_anomaly else 'no'}"
        ]
        snap = RiskSnapshot(sku=str(sku), forecast_daily_demand=daily, days_of_cover=cover,
                            risk_score=score, risk_level=level, anomaly=recent_anomaly,
                            explanation=json.dumps(reasons))
        db.add(snap)
        results.append({"sku": str(sku), "forecast_daily_demand": round(daily, 2),
                        "days_of_cover": round(cover, 2), "supplier_lead_days": lead, "risk_score": round(score, 1),
                        "risk_level": level, "anomaly": recent_anomaly, "explanation": reasons})
    db.commit()
    return sorted(results, key=lambda x: x["risk_score"], reverse=True)
