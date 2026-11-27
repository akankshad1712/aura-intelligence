import json
import pandas as pd
from sqlalchemy.orm import Session
from app.db.models import SalesRecord, DataQualityReport
from app.ml.features import prepare_frame

def ingest_csv(content: bytes, db: Session):
    try:
        raw = pd.read_csv(pd.io.common.BytesIO(content))
    except Exception as exc:
        raise ValueError(f"Unable to parse CSV: {exc}")
    frame = prepare_frame(raw)
    valid_mask = (
        frame["date"].notna() & frame["sku"].notna() &
        (frame["sku"].astype(str).str.strip() != "") &
        frame["units_sold"].notna() & (frame["units_sold"] >= 0) &
        frame["inventory_on_hand"].notna() & (frame["inventory_on_hand"] >= 0) &
        frame["unit_price"].notna() & (frame["unit_price"] > 0) &
        frame["supplier_lead_days"].notna() & (frame["supplier_lead_days"] >= 0)
    )
    rejected = int((~valid_mask).sum())
    clean = frame.loc[valid_mask].copy()
    clean["sku"] = clean["sku"].astype(str).str.strip()
    clean = clean.groupby(["date", "sku"], as_index=False).agg({
        "units_sold": "sum", "inventory_on_hand": "last", "unit_price": "mean",
        "supplier_lead_days": "max", "promotion": "max", "category": "last"
    })
    records = [
        SalesRecord(date=row.date.strftime("%Y-%m-%d"), sku=row.sku,
                    units_sold=float(row.units_sold), inventory_on_hand=float(row.inventory_on_hand),
                    unit_price=float(row.unit_price), supplier_lead_days=float(row.supplier_lead_days),
                    promotion=int(row.promotion), category=str(row.category))
        for row in clean.itertuples(index=False)
    ]
    db.add_all(records)
    report = {
        "input_rows": int(len(raw)), "accepted_rows": len(records), "rejected_rows": rejected,
        "duplicate_groups_aggregated": int(len(frame.loc[valid_mask]) - len(clean)),
        "missing_columns": []
    }
    db.add(DataQualityReport(accepted_rows=len(records), rejected_rows=rejected, report_json=json.dumps(report)))
    db.commit()
    return report

def load_sales_frame(db: Session):
    rows = db.query(SalesRecord).all()
    if not rows:
        return pd.DataFrame()
    return pd.DataFrame([{
        "date": r.date, "sku": r.sku, "units_sold": r.units_sold,
        "inventory_on_hand": r.inventory_on_hand, "unit_price": r.unit_price,
        "supplier_lead_days": r.supplier_lead_days, "promotion": r.promotion,
        "category": r.category
    } for r in rows])
