"""Optional API key authentication for write endpoints."""
from fastapi import Header, HTTPException

from config import get_api_key


async def require_api_key(x_api_key: str | None = Header(default=None, alias="X-API-Key")):
    """Validate X-API-Key header when API_KEY is configured."""
    api_key = get_api_key()
    if not api_key:
        return  # Auth disabled
    if not x_api_key or x_api_key != api_key:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
