from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.logging import configure_logging
from app.core.config import settings
from app.db.database import Base, engine
from app.api.routes import data, models, analytics, actions, knowledge

configure_logging()
Path(settings.model_dir).mkdir(parents=True, exist_ok=True)
Path(settings.knowledge_dir).mkdir(parents=True, exist_ok=True)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AURA Intelligence API",
    description="Enterprise demand intelligence, ML risk analytics and grounded business RAG.",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware, allow_origins=["http://localhost:8501", "http://localhost:3000"],
    allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"]
)
app.include_router(data.router)
app.include_router(models.router)
app.include_router(analytics.router)
app.include_router(actions.router)
app.include_router(knowledge.router)

@app.get("/health")
def health():
    return {"status": "ok", "service": "aura-intelligence"}
