-- PeakFlow MKE Database Schema (PostgreSQL + PostGIS)

-- Enable PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;

-- 1. Identity / Auth
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email TEXT UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL,
    full_name TEXT,
    role TEXT CHECK (role IN ('founder', 'manager', 'crew_lead', 'user')) DEFAULT 'user',
    created_at TIMESTAMPTZ DEFAULT now(),
    updated_at TIMESTAMPTZ DEFAULT now()
);

-- 2. Geography / Property
CREATE TABLE IF NOT EXISTS counties (
    id SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL, -- Milwaukee, Waukesha, Washington, Ozaukee
    fips_code TEXT UNIQUE NOT NULL,
    boundary GEOMETRY(Polygon, 4326)
);

CREATE TABLE IF NOT EXISTS properties (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    address TEXT NOT NULL,
    city TEXT,
    state TEXT DEFAULT 'WI',
    zip_code TEXT,
    county_id INTEGER REFERENCES counties(id),
    location GEOMETRY(Point, 4326),
    parcel_id TEXT, -- From county records
    owner_name TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

-- 3. Market Data
CREATE TABLE IF NOT EXISTS permits (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    property_id UUID REFERENCES properties(id),
    external_permit_id TEXT, -- From Socrata/ArcGIS
    work_description TEXT,
    permit_type TEXT,
    applied_date DATE,
    issued_date DATE,
    status TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS storm_events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_type TEXT, -- Hail, Wind, etc.
    severity TEXT,
    event_date TIMESTAMPTZ,
    boundary GEOMETRY(Polygon, 4326),
    created_at TIMESTAMPTZ DEFAULT now()
);

-- 4. CRM / Network
CREATE TABLE IF NOT EXISTS contacts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    first_name TEXT,
    last_name TEXT,
    type TEXT CHECK (type IN ('adjuster', 'agent', 'realtor', 'property_manager', 'commercial_owner', 'subcontractor', 'supplier', 'customer')),
    email TEXT,
    phone TEXT,
    organization TEXT,
    source TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS lead_scores (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    property_id UUID REFERENCES properties(id),
    score_value INTEGER CHECK (score_value BETWEEN 0 AND 100),
    scored_at TIMESTAMPTZ DEFAULT now(),
    reason_codes TEXT[]
);

-- 5. Sales / Pipeline
CREATE TABLE IF NOT EXISTS deals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    property_id UUID REFERENCES properties(id),
    contact_id UUID REFERENCES contacts(id),
    stage TEXT DEFAULT 'lead_captured',
    total_value NUMERIC(12, 2),
    insurance_claim BOOLEAN DEFAULT FALSE,
    close_probability INTEGER CHECK (close_probability BETWEEN 0 AND 100),
    created_at TIMESTAMPTZ DEFAULT now(),
    updated_at TIMESTAMPTZ DEFAULT now()
);

-- 6. Outreach Automation
CREATE TABLE IF NOT EXISTS outreach_sequences (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    steps JSONB, -- list of delays and actions
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS communications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deal_id UUID REFERENCES deals(id),
    contact_id UUID REFERENCES contacts(id),
    direction TEXT CHECK (direction IN ('inbound', 'outbound')),
    channel TEXT CHECK (channel IN ('sms', 'call', 'email')),
    content TEXT,
    status TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

-- indices for spatial queries
CREATE INDEX IF NOT EXISTS properties_location_idx ON properties USING GIST (location);
CREATE INDEX IF NOT EXISTS storm_events_boundary_idx ON storm_events USING GIST (boundary);
