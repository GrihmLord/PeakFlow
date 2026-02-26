# PeakFlow MKE – Infrastructure Guide

This document describes the infrastructure improvements and how to use them.

## One-Command Startup

From the project root:

**Fast (hybrid)** – DB/Redis in Docker, backend + frontend native (~15–30s):
```bash
npm run dev
```

**Full (all Docker)** – PostgreSQL, Redis, Backend, Frontend in containers:
```bash
npm start
```

- **Frontend**: http://localhost:4000  
- **API docs**: http://localhost:8000/docs  

**Port allocation** (avoids conflicts with other apps like Compass on 3000):
- PeakFlow frontend: **4000**
- PeakFlow API: **8000**
- Compass: **3000** (reserved)

In VS Code/Cursor: **Run Task → PeakFlow: Start All** (or `Ctrl+Shift+B`).  
Then **Run Task → PeakFlow: Open in Browser** to open http://localhost:4000.

---

## Overview

- **Environment**: `.env.example` template, CORS and API key config
- **Testing**: pytest (backend), Vitest (frontend)
- **CI/CD**: GitHub Actions with PostgreSQL and Redis services
- **Docker**: Multi-stage production Dockerfiles, health checks
- **Security**: Optional API key auth, configurable CORS

---

## Environment Variables

Copy `.env.example` to `.env` and fill in values:

```bash
cp .env.example .env
```

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | PostgreSQL connection (use `postgresql+asyncpg://` for async) |
| `REDIS_URL` | Redis for Celery/caching |
| `NEXT_PUBLIC_API_URL` | API base URL for frontend (default: `http://localhost:8000`) |
| `ALLOWED_ORIGINS` | CORS origins, comma-separated (use `*` for dev) |
| `API_KEY` | If set, `X-API-Key` header required on write endpoints |

---

## Running Tests

### Backend (requires PostgreSQL + Redis)

```bash
cd backend
pip install -r requirements.txt
pytest tests/ -v
```

With Docker Compose:

```bash
docker-compose up -d db redis
cd backend
DATABASE_URL=postgresql+asyncpg://admin:password@localhost:5432/peakflow \
REDIS_URL=redis://localhost:6379/0 \
pytest tests/ -v
```

### Frontend

```bash
cd frontend
npm test -- --run
```

---

## CI/CD (GitHub Actions)

The `.github/workflows/ci.yml` workflow runs on push/PR to `main`:

- **Backend**: Sets up Python, PostgreSQL (PostGIS), Redis, applies schema, runs pytest
- **Frontend**: Sets up Node, runs `npm ci`, `npm run build`, `npm test`

---

## Docker

### Local development

```bash
docker-compose up -d
```

- `db` (PostgreSQL + PostGIS) on 5432
- `redis` on 6379
- `backend` (FastAPI) on 8000
- `frontend` (Next.js) on 4000

### Backend Dockerfile

- Multi-stage build
- Non-root user
- Health check on `/health/live`

### Frontend Dockerfile

- Multi-stage build with standalone output
- Non-root user

---

## Health Endpoints

| Endpoint | Purpose |
|----------|---------|
| `GET /health` | Simple health (backwards compatible) |
| `GET /health/live` | Liveness probe |
| `GET /health/ready` | Readiness probe (checks DB + Redis) |

---

## API Key Authentication

When `API_KEY` is set in the environment, write endpoints (e.g. `POST /crm/contacts`) require the `X-API-Key` header:

```bash
curl -X POST http://localhost:8000/crm/contacts \
  -H "X-API-Key: your-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"first_name":"Jane","last_name":"Doe","email":"jane@example.com"}'
```

If `API_KEY` is not set, authentication is disabled (for local development).
