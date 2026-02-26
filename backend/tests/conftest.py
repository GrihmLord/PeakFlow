"""Pytest fixtures for FastAPI tests."""
import os

# Match Docker Compose credentials before any DB imports
os.environ.setdefault(
    "DATABASE_URL",
    f"postgresql+asyncpg://admin:{os.getenv('POSTGRES_PASSWORD', 'password')}@localhost:5432/peakflow",
)
os.environ.setdefault("REDIS_URL", "redis://localhost:6379/0")

import pytest
from httpx import ASGITransport, AsyncClient

from main import app


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
async def client():
    """Async HTTP client for FastAPI app."""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        yield ac
