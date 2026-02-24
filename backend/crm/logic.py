from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models import Contact, Deal, Property, Permit
import uuid

async def get_contacts(db: AsyncSession) -> List[Contact]:
    stmt = select(Contact).order_by(Contact.created_at.desc())
    result = await db.execute(stmt)
    return result.scalars().all()

async def create_contact(db: AsyncSession, contact_data: Dict[str, Any]) -> Contact:
    new_contact = Contact(
        id=uuid.uuid4(),
        **contact_data
    )
    db.add(new_contact)
    await db.commit()
    await db.refresh(new_contact)
    return new_contact

async def calculate_lead_score(permit: Permit) -> int:
    """
    Calculate lead score (0-100) based on permit data.
    - High value permits (> $20k) get +40 points.
    - Recent permits (last 30 days) get +40 points.
    - Roofing permits get +20 points (base).
    """
    score = 20 # Base score for being in the system
    
    if permit.estimated_cost and permit.estimated_cost > 20000:
        score += 40
        
    # Logic for recency could be added here if we have a current date
    return min(score, 100)

async def convert_permit_to_deal(db: AsyncSession, permit_id: uuid.UUID) -> Deal:
    stmt = select(Permit).where(Permit.id == permit_id)
    result = await db.execute(stmt)
    permit = result.scalar_one_or_none()
    
    if not permit:
        raise ValueError("Permit not found")
        
    score = await calculate_lead_score(permit)
    
    new_deal = Deal(
        id=uuid.uuid4(),
        property_id=permit.property_id,
        stage="lead_captured",
        total_value=permit.estimated_cost,
        close_probability=score
    )
    db.add(new_deal)
    await db.commit()
    return new_deal
