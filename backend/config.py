"""Application configuration from environment variables."""
import os
from dotenv import load_dotenv

load_dotenv()


def get_origins() -> list[str]:
    """Parse ALLOWED_ORIGINS; returns ['*'] if '*' or unset."""
    raw = os.getenv("ALLOWED_ORIGINS", "*").strip()
    if raw == "*":
        return ["*"]
    return [o.strip() for o in raw.split(",") if o.strip()]


def get_api_key() -> str | None:
    """Return API_KEY if set; None otherwise."""
    return os.getenv("API_KEY") or None


def get_redis_url() -> str:
    """Return Redis URL for health checks and Celery."""
    return os.getenv("REDIS_URL", "redis://localhost:6379/0")
