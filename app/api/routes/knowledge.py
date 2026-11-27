from pathlib import Path
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from pydantic import BaseModel, Field
from app.core.config import settings
from app.rag.answer import answer_question
from app.api.deps import require_api_key

router = APIRouter(prefix="/api/v1/knowledge", tags=["RAG"])

@router.post("/ingest", dependencies=[Depends(require_api_key)])
async def ingest(file: UploadFile = File(...)):
    suffix = Path(file.filename).suffix.lower()
    if suffix not in {".txt", ".md"}:
        raise HTTPException(400, "For this implementation upload .txt or .md documents.")
    content = await file.read()
    if len(content) > 2_000_000:
        raise HTTPException(413, "File exceeds 2 MB.")
    base = Path(settings.knowledge_dir)
    base.mkdir(parents=True, exist_ok=True)
    safe_name = Path(file.filename).name
    (base / safe_name).write_bytes(content)
    return {"stored": safe_name, "bytes": len(content)}

class AskRequest(BaseModel):
    question: str = Field(min_length=5, max_length=1500)

@router.post("/ask")
def ask(payload: AskRequest):
    return answer_question(payload.question)
