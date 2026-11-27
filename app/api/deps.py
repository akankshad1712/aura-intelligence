from fastapi import Header, HTTPException
from app.core.config import settings

def require_api_key(x_api_key: str = Header(default="")):
    if not settings.aura_api_key or x_api_key != settings.aura_api_key:
        raise HTTPException(status_code=401, detail="Missing or invalid API key.")
