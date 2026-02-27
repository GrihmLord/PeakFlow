import asyncio
from database import AsyncSessionLocal, engine
from sqlalchemy import text
from connectors.milwaukee_ckan import MilwaukeeCKANConnector
from connectors.national_socrata import NationalSocrataConnector

async def get_count(table):
    async with engine.connect() as conn:
        res = await conn.execute(text(f"SELECT count(*) FROM {table}"))
        return res.scalar()

async def run_sync():
    print(f"Pre-sync counts - Permits: {await get_count('permits')}, Properties: {await get_count('properties')}")
    
    # 1. Initialize Connectors
    chicago_mappings = {
        'id_field': 'permit_',
        'address_fields': ['street_number', 'street_direction', 'street_name'],
        'description_field': 'work_description',
        'type_field': 'permit_type',
        'date_field': 'application_start_date',
        'issue_date_field': 'issue_date',
        'cost_field': 'total_fee',
        'lat_field': 'latitude',
        'lng_field': 'longitude'
    }

    nyc_mappings = {
        'id_field': 'job__',
        'address_fields': ['house__', 'street_name'],
        'type_field': 'job_type',
        'date_field': 'filing_date',
        'issue_date_field': 'issuance_date',
        'status_field': 'permit_status',
        'lat_field': 'gis_latitude',
        'lng_field': 'gis_longitude'
    }
    
    connectors = [
        MilwaukeeCKANConnector(),
        NationalSocrataConnector(
            name="chicago_socrata",
            domain="data.cityofchicago.org",
            dataset_id="ydr8-5enu",
            city="Chicago",
            state="IL",
            mappings=chicago_mappings
        ),
        NationalSocrataConnector(
            name="nyc_socrata",
            domain="data.cityofnewyork.us",
            dataset_id="ipu4-2q9a",
            city="New York",
            state="NY",
            mappings=nyc_mappings
        )
    ]
    
    async with AsyncSessionLocal() as db:
        print("Starting unified sync session...")
        async with db.begin():
            for connector in connectors:
                print(f"Syncing {connector.name}...")
                try:
                    raw = await connector.fetch_raw()
                    normalized = connector.normalize(raw)
                    print(f"[{connector.name}] Normalized {len(normalized)} records.")
                    await connector.upsert(db, normalized)
                    print(f"[{connector.name}] Done syncing.")
                except Exception as e:
                    print(f"[{connector.name}] Failed: {e}")
            
            print("Committing multi-state transaction...")
        print("Transaction committed.")
            
    print(f"Post-sync counts - Permits: {await get_count('permits')}, Properties: {await get_count('properties')}")

if __name__ == "__main__":
    asyncio.run(run_sync())
