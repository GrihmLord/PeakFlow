from sqlalchemy.ext.asyncio import AsyncSession
from connectors.milwaukee_socrata.py import MilwaukeeSocrataConnector # Error in path? I should check.
from database import AsyncSessionLocal
import asyncio

async def run_sync():
    from connectors.milwaukee_socrata import MilwaukeeSocrataConnector
    
    # Building Permits endpoint: 8p9s-msh8
    connectors = [
        MilwaukeeSocrataConnector("8p9s-msh8")
    ]
    
    async with AsyncSessionLocal() as db:
        for connector in connectors:
            print(f"Syncing {connector.name}...")
            raw = await connector.fetch_raw()
            normalized = connector.normalize(raw)
            await connector.upsert(db, normalized)
            print(f"Done syncing {connector.name}")

if __name__ == "__main__":
    asyncio.run(run_sync())
