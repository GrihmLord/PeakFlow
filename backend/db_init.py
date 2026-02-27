import asyncio
from database import engine
from models import Base
from sqlalchemy import text

async def init_db():
    async with engine.begin() as conn:
        print("Enabling PostGIS...")
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis;"))
        print("Creating all tables...")
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
        print("Done!")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(init_db())
