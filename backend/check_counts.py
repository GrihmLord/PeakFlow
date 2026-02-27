import asyncio
from sqlalchemy import text
from database import engine

async def check_counts():
    print(f"DEBUG: Using engine with URL: {engine.url}")
    async with engine.connect() as conn:
        res = await conn.execute(text("SELECT count(*) FROM permits"))
        print(f"Permits Count: {res.scalar()}")
        
        res = await conn.execute(text("SELECT count(*) FROM properties"))
        print(f"Properties Count: {res.scalar()}")
        
        print("\nLast 5 Permits:")
        res = await conn.execute(text("SELECT id, external_permit_id, work_description FROM permits ORDER BY applied_date DESC LIMIT 5"))
        for row in res.fetchall():
            print(f"  {row.external_permit_id}: {row.work_description[:50]}")

if __name__ == "__main__":
    asyncio.run(check_counts())
