import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv()
import redis.asyncio as redis
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from typing import List, Dict, Any
import models
from database import get_db, engine
from base import Base
import crm.logic as crm_logic
import ai.logic as ai_logic
from config import get_origins
from auth import require_api_key

app = FastAPI(title="PeakFlow MKE API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Health Checks ---
@app.get("/api/health")
async def health():
    """Simple health check (backwards compatible)."""
    return {"status": "healthy"}

@app.get("/api/health/live")
async def liveness():
    """Liveness probe: process is running."""
    return {"status": "ok"}

@app.get("/api/health/ready")
async def readiness(db: AsyncSession = Depends(get_db)):
    """Readiness probe: DB and Redis are reachable."""
    errors = []
    try:
        await db.execute(text("SELECT 1"))
    except Exception as e:
        errors.append(f"database: {str(e)}")
    try:
        from config import get_redis_url
        r = redis.from_url(get_redis_url())
        await r.ping()
        await r.close()
    except Exception as e:
        errors.append(f"redis: {str(e)}")
    if errors:
        raise HTTPException(status_code=503, detail={"status": "unhealthy", "errors": errors})
    return {"status": "ready"}

# --- CRM Endpoints ---
@app.get("/api/crm/contacts", response_model=List[Dict[str, Any]])
async def list_contacts(db: AsyncSession = Depends(get_db)):
    return await crm_logic.get_contacts(db)

@app.post("/api/crm/contacts", dependencies=[Depends(require_api_key)])
async def add_contact(contact_data: Dict[str, Any], db: AsyncSession = Depends(get_db)):
    return await crm_logic.create_contact(db, contact_data)

# --- Market Intelligence Endpoints ---
@app.get("/api/leads/permits")
async def list_leads(db: AsyncSession = Depends(get_db)):
    from sqlalchemy.future import select
    stmt = select(models.Permit).order_by(models.Permit.applied_date.desc()).limit(100)
    result = await db.execute(stmt)
    return result.scalars().all()

# --- AI Helper Endpoints ---
@app.post("/api/ai/analyze")
async def analyze_intent(data: Dict[str, Any]):
    transcript = data.get("transcript")
    if not transcript:
        raise HTTPException(status_code=400, detail="Transcript required")
    return {"analysis": await ai_logic.summarize_call(transcript)}

if __name__ == "__main__":
    import uvicorn
    from dotenv import load_dotenv
    load_dotenv()
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run("main:app", host=host, port=port, reload=True)
