import asyncio
from sqlalchemy import text
from database import engine

async def test_persistence():
    async with engine.begin() as conn:
        print("Inserting test user...")
        await conn.execute(text("INSERT INTO users (email, hashed_password, full_name) VALUES ('test@example.com', 'pass', 'Test User')"))
        print("Inserted.")

async def verify_persistence():
    async with engine.connect() as conn:
        print("Checking for test user...")
        result = await conn.execute(text("SELECT email FROM users WHERE email='test@example.com'"))
        user = result.fetchone()
        if user:
            print(f"FOUND: {user[0]}")
        else:
            print("NOT FOUND")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "verify":
        asyncio.run(verify_persistence())
    else:
        asyncio.run(test_persistence())
