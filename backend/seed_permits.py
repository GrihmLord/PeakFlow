import asyncio
import uuid
from datetime import datetime
from sqlalchemy import text
from database import engine, AsyncSessionLocal
from models import Property, Permit

async def seed_manual():
    print("Seeding manual roofing permits...")
    async with AsyncSessionLocal() as db:
        async with db.begin():
            # Sample Milwaukee Roofing Permits
            permits_data = [
                {
                    "address": "123 E WISCONSIN AVE",
                    "ext_id": "PERMIT-001",
                    "desc": "ROOF REPLACEMENT AND SHINGLE REPAIR",
                    "cost": 15000.00,
                    "lat": 43.0389,
                    "lng": -87.9065
                },
                {
                    "address": "456 N BROADWAY",
                    "ext_id": "PERMIT-002",
                    "desc": "COMMERCIAL ROOFING INSTALLATION",
                    "cost": 45000.00,
                    "lat": 43.0365,
                    "lng": -87.9092
                },
                {
                    "address": "789 W MICHIGAN ST",
                    "ext_id": "PERMIT-003",
                    "desc": "ROOF REPAIR AFTER STORM DAMAGE",
                    "cost": 8500.00,
                    "lat": 43.035,
                    "lng": -87.915
                }
            ]
            
            for data in permits_data:
                # Add Property
                prop = Property(
                    id=uuid.uuid4(),
                    address=data["address"],
                    city="Milwaukee",
                    state="WI"
                )
                db.add(prop)
                await db.flush()
                
                # Add Permit
                permit = Permit(
                    id=uuid.uuid4(),
                    property_id=prop.id,
                    external_permit_id=data["ext_id"],
                    work_description=data["desc"],
                    permit_type="ROOFING",
                    applied_date=datetime.now(),
                    issued_date=datetime.now(),
                    status="OPEN",
                    estimated_cost=data["cost"]
                )
                db.add(permit)
                print(f"  Seeded permit for {data['address']}")
                
    print("Manual seeding complete.")

if __name__ == "__main__":
    asyncio.run(seed_manual())
