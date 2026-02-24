# PeakFlow MKE: Milwaukee Roofing Growth OS

A comprehensive operating system for Milwaukee roofing businesses to manufacture network leverage through market intelligence, automated outreach, and disciplined pipeline execution.

[![Changelog](https://img.shields.io/badge/changelog-v0.1.0-blue)](docs/CHANGELOG.md)
[![Roadmap](https://img.shields.io/badge/roadmap-2026-green)](docs/ROADMAP.md)

## ??? Architecture Overview

PeakFlow MKE uses a modern, decoupled architecture designed for geospatial performance and high-velocity outreach.

\\\mermaid
graph TD
    User((User))
    FE[Next.js Frontend]
    BE[FastAPI Backend]
    DB[(PostgreSQL + PostGIS)]
    RD[(Redis + Celery)]
    AI[OpenAI Intelligence]
    TW[Twilio / Stripe]

    User <--> FE
    FE <--> BE
    BE <--> DB
    BE <--> RD
    BE <--> AI
    BE <--> TW
\\\

## ?? Project Structure

\\\	ext
peakflow/
+-- backend/                # FastAPI Application
¦   +-- ai/                 # AI Copilot & Logic
¦   +-- connectors/         # Data ingestion connectors
¦   +-- crm/                # CRM business logic
¦   +-- integrations/       # Twilio, Stripe, OpenAI handlers
¦   +-- models.py           # SQLAlchemy/GeoAlchemy2 Models
¦   +-- main.py             # API Entry Point
+-- frontend/               # Next.js Application
¦   +-- src/
¦   ¦   +-- app/            # App Router (Pages & Layouts)
¦   ¦   +-- components/     # UI Components (shadcn/ui)
¦   ¦   +-- lib/            # Utilities & API Hooks
+-- docs/                   # Project Documentation
¦   +-- CHANGELOG.md        # Project history
¦   +-- ROADMAP.md          # Future Development Phases
+-- docker-compose.yml      # Local Services (DB, Redis, API)
\\\

## ?? Getting Started

### Prerequisites
- Docker and Docker Compose
- Node.js (v20+)
- Mapbox Access Token
- OpenAI API Key

### Installation & Development

1. **Clone and Setup**
   \\\ash
   git clone <repository-url>
   cd peakflow
   \\\

2. **Environment Variables**
   Create a .env file in the root based on individual module requirements (Mapbox, OpenAI, Twilio tokens).

3. **Launch Infrastructure**
   \\\ash
   docker-compose up -d
   \\\
   *This starts the PostgreSQL (PostGIS) bus and the Backend API.*

4. **Frontend Development**
   \\\ash
   cd frontend
   npm install
   npm run dev
   \\\

## ??? Core Modules

- **Market Intelligence**: Automatic ingestion of Milwaukee permit/property data and county parcel layers using PostGIS.
- **Lead Dashboard**: Geospatial heatmap and scoring for high-intent streets based on roof age and storm history.
- **Relationship CRM**: Graphing for adjusters, agents, and referral partners to identify network leverage.
- **AI Copilot**: Automated call summaries, follow-up drafting, and intent analysis.
- **Production Ops**: Real-time job board and crew management (Phase 3).

## ?? Documentation

- [Changelog](docs/CHANGELOG.md) - Project history and versioning.
- [Roadmap](docs/ROADMAP.md) - Planned features and growth phases.
- **API Docs**: Available at http://localhost:8000/docs when the backend is running.
