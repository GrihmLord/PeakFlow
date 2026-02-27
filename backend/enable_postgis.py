import asyncio
from database import engine
from sqlalchemy import text

async def execute_sql():
    async with engine.begin() as conn:
        print("Enabling PostGIS...")
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis;"))
        print("Done!")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(execute_sql())
