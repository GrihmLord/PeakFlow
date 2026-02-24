from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from models import Deal

PIPELINE_STAGES = [
    "lead_captured",
    "attempting_contact",
    "inspection_scheduled",
    "inspected",
    "estimate_drafted",
    "insurance_review",
    "estimate_sent",
    "follow_up",
    "closed_won",
    "closed_lost"
]

async def update_deal_stage(db: AsyncSession, deal_id: str, new_stage: str):
    if new_stage not in PIPELINE_STAGES:
        raise ValueError("Invalid stage")
    # Update stage in DB
    pass

async def get_pipeline_summary(db: AsyncSession):
    # Aggregate deals by stage
    pass
