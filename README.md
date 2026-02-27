# PeakFlow Global: The Roofing Growth OS

> **Manufacturing Network Leverage for the Modern Roofing Enterprise.**

PeakFlow Global is a comprehensive, enterprise-grade operating system designed specifically for continental roofing contractors. It bridges the gap between raw geospatial data and actionable revenue through intelligent multi-state market ingestion, relationship-gated CRM, and AI-orchestrated sales workflows.

---

## 🚀 Core Capabilities

### 🌍 GIS Intelligence & Market Ingestion
Automated, real-time ingestion of National municipal data layers (Chicago, New York, Milwaukee, etc.).
- **Socrata Integration**: Direct feeds from unified Open Data APIs for residential roofing permits and MPROP property data.
- **ArcGIS Connectors**: High-fidelity parcel mapping and tax layer synchronization.
- **PostGIS Engine**: Geospatial indices for neighborhood-level lead scoring and storm event identification.

### 🕸️ Growth CRM & Relationship Graphing
Moving beyond standard contact management by mapping the industry's social topography.
- **Network Leverage**: Track relationships between adjusters, agents, and referral partners.
- **Lead Scoring**: Proximity-based prioritization on high-intent streets with aging roofing stock.
- **Activity Intelligence**: Automated intent analysis from call notes and communication history.

### 🤖 AI Orchestration Layer
A deterministic "Next Best Action" engine powered by OpenAI.
- **Automated Summaries**: Instant post-call analysis and sentiment tracking.
- **Drafting Assistant**: AI-generated follow-up sequences tailored to specific homeowner pain points.
- **Lead Enrichment**: Automatic classification of lead quality based on permit history and geospatial markers.

---

## 🛠️ Technical Architecture

PeakFlow Global utilizes a decoupled, high-performance architecture designed for scale and geospatial efficiency natively supporting Vercel Monorepo deployment.

```mermaid
graph TD
    subgraph Ingestion
        SOC[Socrata API]
        ARC[ArcGIS API]
        OWM[Weather/Storm Data]
    end

    subgraph Core_Engine["Growth OS (FastAPI)"]
        GIS[PostGIS Engine]
        CRM[Relationship Graph]
        AI[AI Copilot Layer]
    end

    subgraph Interface
        DASH[Next.js Dashboard]
        MAPVIEW[Mapbox GL JS]
    end

    subgraph Outreach
        TWI[Twilio SMS/Voice]
        STP[Stripe Payments]
        DSG[DocuSign]
    end

    SOC --> GIS
    ARC --> GIS
    GIS --> CRM
    CRM --> AI
    AI --> Interface
    Interface --> Outreach
```

### Tech Stack
- **Backend**: FastAPI (Python 3.11+), SQLAlchemy, GeoAlchemy2, Celery/Redis.
- **Storage**: PostgreSQL with PostGIS extension.
- **Frontend**: Next.js 14 (App Router), Tailwind CSS, shadcn/ui, TanStack Query.
- **Geospatial**: Mapbox GL JS for interactive heatmap visualization.

---

## 📂 Project Anatomy

```text
peakflow/
├── backend/                # FastAPI Application Core
│   ├── ai/                 # AI Copilot & Intent Logic
│   ├── connectors/         # Data Ingestion (Socrata, ArcGIS)
│   ├── crm/                # Relationship Graphing & Lead Management
│   ├── integrations/       # Twilio, Stripe, OpenAI Handlers
│   ├── models.py           # SQLAlchemy/GeoAlchemy2 Spatial Models
│   └── main.py             # API Entry Point
├── frontend/               # Next.js Application
│   ├── src/app/            # High-Fidelity Dashboards & Routes
│   ├── src/components/     # UI Design System (shadcn/ui)
│   └── src/lib/            # State Management & API Hooks
├── docs/                   # Engineering & Product Documentation
│   ├── CHANGELOG.md        # Versioned history & error logs
│   └── ROADMAP.md          # 2026 Development Strategy
└── docker-compose.yml      # Local Services (DB, Redis, API)
```

---

## 🚦 Getting Started

### Prerequisites
- **Docker Desktop** – for PostgreSQL + Redis (db only in hybrid mode)
- **Node.js 20+** – for frontend and root scripts
- **Python 3.11+** – for backend (hybrid mode only)
- **API Access** – Mapbox Token, OpenAI Key, Twilio Credentials

### Quick Setup

1. **Prerequisites**
   - Docker Desktop running
   - Node.js 20+ (for `npm start`)

2. **Environment** (optional)
   ```bash
   cp .env.example .env
   # Edit .env with API keys (Mapbox, OpenAI, etc.)
   ```

3. **Start Everything**

   **Fast (recommended)** – hybrid: DB/Redis in Docker, backend + frontend native:
   ```bash
   pip install -r backend/requirements.txt  # once
   npm run dev
   ```
   ~15–30 seconds startup. Hot reload on both frontend and backend.

   **Full** – all services in Docker (prod-like):
   ```bash
   npm start
   ```

   Both serve:
   - **Frontend**: http://localhost:4000
   - **API docs**: http://localhost:8000/docs

   Or from VS Code/Cursor: `Ctrl+Shift+B` → **Run Task → PeakFlow: Dev (Hybrid)**

4. **Detached mode** (background)
   ```bash
   npm run start:docker:detached
   ```

5. **Stop services**
   ```bash
   npm run stop
   ```

6. **Run tests**
   - Backend (with `db` and `redis` running): `cd backend && pytest tests/ -v`
   - Frontend: `cd frontend && npm test -- --run`

---

## 📄 Documentation & Support

- **Changelog**: [Read recent updates and fixes](docs/CHANGELOG.md).
- **Roadmap**: [View the 2026 feature horizon](docs/ROADMAP.md).
- **API Reference**: Swagger UI available at `http://localhost:8000/docs` in development.

---

© 2026 PeakFlow Global OS. All Rights Reserved.
