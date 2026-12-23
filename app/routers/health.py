from fastapi import APIRouter, HTTPException
from app.db import is_db_up

router = APIRouter()

@router.get("/health")
def health():
    if is_db_up():
        return {"status": "ok"}
    raise HTTPException(503, "Database is not available at the moment")
