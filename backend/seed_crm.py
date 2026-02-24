import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from models import Contact
import uuid
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://admin:password@localhost:5432/peakflow")

async def seed_contacts():
    engine = create_async_engine(DATABASE_URL, echo=True)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    contacts = [
        {
            "first_name": "Sarah",
            "last_name": "Miller",
            "type": "agent",
            "email": "sarah.miller@statefarm.com",
            "phone": "414-555-0101",
            "organization": "State Farm",
            "source": "Referral"
        },
        {
            "first_name": "Bob",
            "last_name": "Richardson",
            "type": "adjuster",
            "email": "bob.r@libertymutual.com",
            "phone": "414-555-0102",
            "organization": "Liberty Mutual",
            "source": "Direct"
        },
        {
            "first_name": "James",
            "last_name": "Wilson",
            "type": "property_manager",
            "email": "j.wilson@mke-rentals.com",
            "phone": "414-555-0103",
            "organization": "MKE Rentals",
            "source": "Outreach"
        }
    ]

    async with async_session() as session:
        for c_data in contacts:
            contact = Contact(
                id=uuid.uuid4(),
                created_at=datetime.utcnow(),
                **c_data
            )
            session.add(contact)
        await session.commit()
    
    print("Successfully seeded contacts!")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(seed_contacts())
