from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict, Any
import models
from database import get_db, engine
from base import Base
import crm.logic as crm_logic
import ai.logic as ai_logic

app = FastAPI(title="PeakFlow MKE API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- CRM Endpoints ---
@app.get("/crm/contacts", response_model=List[Dict[str, Any]])
async def list_contacts(db: AsyncSession = Depends(get_db)):
    return await crm_logic.get_contacts(db)

@app.post("/crm/contacts")
async def add_contact(contact_data: Dict[str, Any], db: AsyncSession = Depends(get_db)):
    return await crm_logic.create_contact(db, contact_data)

# --- Market Intelligence Endpoints ---
@app.get("/leads/permits")
async def list_leads(db: AsyncSession = Depends(get_db)):
    from sqlalchemy.future import select
    stmt = select(models.Permit).order_by(models.Permit.applied_date.desc()).limit(100)
    result = await db.execute(stmt)
    return result.scalars().all()

# --- AI Helper Endpoints ---
@app.post("/ai/analyze")
async def analyze_intent(data: Dict[str, Any]):
    transcript = data.get("transcript")
    if not transcript:
        raise HTTPException(status_code=400, detail="Transcript required")
    return {"analysis": await ai_logic.summarize_call(transcript)}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    from dotenv import load_dotenv
    load_dotenv()
    port = int(os.getenv("PORT", 9000))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run("main:app", host=host, port=port, reload=True)
