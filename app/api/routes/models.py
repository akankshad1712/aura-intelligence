from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pathlib import Path
import json
from app.db.database import get_db
from app.services.ingestion import load_sales_frame
from app.ml.forecasting import train_model
from app.core.config import settings
from app.api.deps import require_api_key

router = APIRouter(prefix="/api/v1/models", tags=["models"])

@router.post("/train", dependencies=[Depends(require_api_key)])
def train(db: Session = Depends(get_db)):
    df = load_sales_frame(db)
    if df.empty:
        raise HTTPException(400, "Ingest data first.")
    try:
        return {"status": "trained", "metrics": train_model(df)}
    except ValueError as exc:
        raise HTTPException(422, str(exc))

@router.get("/status")
def status():
    p = Path(settings.model_dir) / "metrics.json"
    return {"trained": p.exists(), "metrics": json.loads(p.read_text()) if p.exists() else None}
