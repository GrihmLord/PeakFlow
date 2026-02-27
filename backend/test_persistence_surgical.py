import asyncio
import uuid
from sqlalchemy import text
from database import AsyncSessionLocal, engine
from models import Property, Permit

async def test_persistence():
    print("Testing single-record persistence...")
    async with AsyncSessionLocal() as db:
        async with db.begin():
            address = f"TEST ADDRESS {uuid.uuid4()}"
            print(f"Adding property: {address}")
            prop = Property(
                id=uuid.uuid4(),
                address=address,
                city="Milwaukee",
                state="WI"
            )
            db.add(prop)
            await db.flush()
            print(f"Property added and flushed. ID: {prop.id}")
            
            permit = Permit(
                id=uuid.uuid4(),
                property_id=prop.id,
                external_permit_id=f"T-{uuid.uuid4()}",
                work_description="TEST PERMIT",
                permit_type="ROOFING",
                status="OPEN"
            )
            db.add(permit)
            print("Permit added.")
        
        # Transaction committed here by 'async with db.begin()'
        print("Transaction supposedly committed.")

    async with engine.connect() as conn:
        res = await conn.execute(text("SELECT count(*) FROM properties WHERE address LIKE 'TEST ADDRESS %'"))
        count = res.scalar()
        print(f"Post-test properties count (TEST ADDRESS): {count}")
        
        res = await conn.execute(text("SELECT count(*) FROM permits"))
        total = res.scalar()
        print(f"Total permits now: {total}")

if __name__ == "__main__":
    asyncio.run(test_persistence())
