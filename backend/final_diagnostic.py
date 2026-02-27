import asyncio
import uuid
import requests
from datetime import datetime
from sqlalchemy import text
from database import AsyncSessionLocal, engine
from models import Property, Permit
from sqlalchemy.future import select

async def final_diagnostic():
    print("Running final diagnostic...")
    rid = '828e9630-d7cb-42e4-960e-964eae916397'
    url = 'https://data.milwaukee.gov/api/3/action/datastore_search'
    
    # 1. Fetch some permits that definitely should be there
    # We'll take the first 1000 and look for ROOF
    print("Fetching 1000 records for local filtering...")
    r = requests.get(url, params={'resource_id': rid, 'limit': 1000})
    records = r.json().get('result', {}).get('records', [])
    
    keywords = ["ROOF", "SHINGLE", "SOFFIT", "FASCIA", "GUTTER"]
    targets = []
    for item in records:
        desc = (item.get("work_description") or "").upper()
        if any(kw in desc for kw in keywords):
            targets.append(item)
    
    print(f"Found {len(targets)} candidate roofing permits in first 1000 records.")
    
    async with AsyncSessionLocal() as db:
        async with db.begin():
            # Clear previous tests (except the surgical one if we want to keep it)
            # Actually, let's just add new ones
            for i, item in enumerate(targets[:10]): # Just take 10 to be sure
                addr = f"{item.get('street_number', '')} {item.get('street_name', '')} {item.get('street_suffix', '')}".strip()
                pid = item.get("permit_number")
                
                print(f"  Adding: {addr} ({pid})")
                prop = Property(id=uuid.uuid4(), address=addr, city="Milwaukee", state="WI")
                db.add(prop)
                await db.flush()
                
                permit = Permit(
                    id=uuid.uuid4(),
                    property_id=prop.id,
                    external_permit_id=pid,
                    work_description=item.get("work_description"),
                    status=item.get("status")
                )
                db.add(permit)
                await db.flush()
            
            print(f"Loop finished. Session new: {len(db.new)}")
        print("Transaction committed.")
    
    async with engine.connect() as conn:
        res = await conn.execute(text("SELECT count(*) FROM permits"))
        count = res.scalar()
        print(f"COMMITTED PERMITS COUNT (from engine): {count}")
        
    async with AsyncSessionLocal() as db:
        res = await db.execute(select(Permit))
        rows = res.scalars().all()
        print(f"COMMITTED PERMITS COUNT (from session): {len(rows)}")
        for r in rows[:3]:
            print(f"  Permit: {r.external_permit_id} | {r.work_description[:30]}")

if __name__ == "__main__":
    asyncio.run(final_diagnostic())
