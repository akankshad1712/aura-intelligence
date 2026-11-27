import json
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import DataQualityReport
from app.api.deps import require_api_key
from app.services.ingestion import ingest_csv

router = APIRouter(prefix="/api/v1/data", tags=["data"])

@router.post("/ingest", dependencies=[Depends(require_api_key)])
async def ingest(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(400, "Upload a CSV file.")
    try:
        return ingest_csv(await file.read(), db)
    except ValueError as exc:
        raise HTTPException(422, str(exc))

@router.get("/quality")
def quality(db: Session = Depends(get_db)):
    report = db.query(DataQualityReport).order_by(DataQualityReport.id.desc()).first()
    return json.loads(report.report_json) if report else {"message": "No ingestion report yet."}
