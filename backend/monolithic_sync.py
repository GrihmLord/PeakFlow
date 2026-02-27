import asyncio
import uuid
import requests
from datetime import datetime
from decimal import Decimal
from sqlalchemy import text
from database import AsyncSessionLocal, engine
from models import Property, Permit
from sqlalchemy.future import select

async def run_monolithic_sync():
    print("Starting monolithic sync...")
    rid = '828e9630-d7cb-42e4-960e-964eae916397'
    url = 'https://data.milwaukee.gov/api/3/action/datastore_search'
    
    # 1. Fetch
    print("Fetching 100 records...")
    r = requests.get(url, params={'resource_id': rid, 'limit': 100, 'q': 'ROOF'})
    res = r.json()
    records = res.get('result', {}).get('records', [])
    print(f"Fetched {len(records)} records.")
    
    keywords = ["ROOF", "SHINGLE", "SOFFIT", "FASCIA", "GUTTER"]
    
    async with AsyncSessionLocal() as db:
        async with db.begin():
            for i, item in enumerate(records):
                desc = (item.get("work_description") or "").upper()
                addr = f"{item.get('street_number', '')} {item.get('street_name', '')} {item.get('street_suffix', '')}".strip()
                print(f"  Analysing: {addr} | Desc: {desc[:50]}")
                
                if not any(kw in desc for kw in keywords):
                    print("    Skipped: No keywords matched.")
                    continue
                
                if not addr or not item.get("permit_number"):
                    print("    Skipped: Missing address or permit number.")
                    continue
                
                # Property
                stmt = select(Property).where(Property.address == addr)
                res_p = await db.execute(stmt)
                prop = res_p.scalar_one_or_none()
                if not prop:
                    prop = Property(id=uuid.uuid4(), address=addr, city="Milwaukee", state="WI")
                    db.add(prop)
                    await db.flush()
                
                # Permit
                permit_id = item.get("permit_number")
                stmt = select(Permit).where(Permit.external_permit_id == permit_id)
                res_perm = await db.execute(stmt)
                permit = res_perm.scalar_one_or_none()
                if not permit:
                    permit = Permit(
                        id=uuid.uuid4(),
                        property_id=prop.id,
                        external_permit_id=permit_id,
                        work_description=item.get("work_description"),
                        status=item.get("status")
                    )
                    db.add(permit)
                
                if i % 10 == 0:
                    print(f"  Buffered {i}... Session new: {len(db.new)}")
            
            print("Committing...")
    print("Committed.")

async def check_count():
    async with engine.connect() as conn:
        res = await conn.execute(text("SELECT count(*) FROM permits"))
        print(f"TOTAL PERMITS: {res.scalar()}")

if __name__ == "__main__":
    asyncio.run(run_monolithic_sync())
    asyncio.run(check_count())
