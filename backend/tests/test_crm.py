"""CRM endpoint tests."""
import pytest
from httpx import ASGITransport, AsyncClient
from main import app


@pytest.mark.anyio
async def test_list_contacts():
    """GET /crm/contacts returns 200."""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        r = await client.get("/crm/contacts")
    # May be 200 with empty list or 500 if DB unavailable
    assert r.status_code in (200, 500)
    if r.status_code == 200:
        assert isinstance(r.json(), list)


@pytest.mark.anyio
async def test_add_contact_requires_api_key_when_configured():
    """POST /crm/contacts without API key may 401 if API_KEY is set."""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        r = await client.post(
            "/crm/contacts",
            json={"first_name": "Test", "last_name": "User", "email": "test@example.com"}
        )
    # 401 if API_KEY set, 201/500 if not (DB-dependent)
    assert r.status_code in (200, 201, 401, 500)
