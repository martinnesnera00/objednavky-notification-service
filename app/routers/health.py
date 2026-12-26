from fastapi import APIRouter, HTTPException
from app.db import is_db_up

router = APIRouter(prefix="/health")

@router.get("/ready")
def ready():
    if is_db_up():
        return {"status": "ok"}
    raise HTTPException(503, "Database is not available at the moment")

@router.get("/live")
async def live():
    return {"status": "ok"}
