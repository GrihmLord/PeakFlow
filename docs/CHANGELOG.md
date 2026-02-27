# Changelog

All notable changes to the PeakFlow MKE project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-02-23

### Added
- **Initial Project Structure**: Base directory with backend/ (FastAPI) and frontend/ (Next.js).
- **Core Models**: SQLAlchemy/GeoAlchemy2 models for User, County, Property, Permit, Deal, Contact, Activity, and Communication.
- **Market Intelligence**: Infrastructure for multi-state permit/property data ingestion with PostGIS support.
- **CRM Module**: Relationship management for adjusters, agents, and referral partners.
- **AI Intelligence**: Backend logic for automated call summaries and follow-up drafting.
- **Integrations**: 
  - Twilio handler for SMS/Voice communications.
  - Stripe handler for payment processing.
- **Frontend Dashboard**:
  - Main landing page with modern aesthetic.
  - Dashboard layout including CRM, Leads, Analytics, and Production sections.
  - Geospatial visualization placeholders using Mapbox.
- **CI/CD Foundation**: Docker Compose configuration for local development.
- **Comprehensive Documentation**:
  - Initialized CHANGELOG.md to track project evolution.
  - Created ROADMAP.md outlining the 4-phase development strategy for 2026.
  - Expanded README.md with architecture visualization, project tree, and setup guides.

### Fixed
- **Module Imports**: Resolved incorrect syntax in `sync_service.py` where `.py` extension was included in import paths.
- **Environment Parity**: Implemented `diagnostic.py` to troubleshoot `PYTHONPATH` and module discovery issues during backend initialization.
- **Database Initialization**: Fixed PostGIS extension availability by ensuring `CREATE EXTENSION postgis;` is executed during container startup.
- **Integration Dependencies**: Added checks and documentation for required `MAPBOX_ACCESS_TOKEN` and `OPENAI_API_KEY` to prevent silent failures in frontend/backend services.

