from sqlalchemy import Column, String, Integer, DateTime, Boolean, Numeric, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID, JSONB
from geoalchemy2 import Geometry
from base import Base
import uuid
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(String, default="user")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class County(Base):
    __tablename__ = "counties"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)
    fips_code = Column(String, unique=True, nullable=False)
    boundary = Column(Geometry("POLYGON", srid=4326))

class Property(Base):
    __tablename__ = "properties"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    address = Column(String, nullable=False)
    city = Column(String)
    state = Column(String, default="WI")
    zip_code = Column(String)
    county_id = Column(Integer, ForeignKey("counties.id"))
    location = Column(Geometry("POINT", srid=4326))
    parcel_id = Column(String)
    owner_name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Permit(Base):
    __tablename__ = "permits"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id"))
    external_permit_id = Column(String)
    work_description = Column(String)
    permit_type = Column(String)
    applied_date = Column(DateTime)
    issued_date = Column(DateTime)
    status = Column(String)
    estimated_cost = Column(Numeric(12, 2))
    created_at = Column(DateTime, default=datetime.utcnow)

class Deal(Base):
    __tablename__ = "deals"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id"))
    contact_id = Column(UUID(as_uuid=True), ForeignKey("contacts.id"))
    stage = Column(String, default="lead_captured")
    total_value = Column(Numeric(12, 2))
    insurance_claim = Column(Boolean, default=False)
    close_probability = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Contact(Base):
    __tablename__ = "contacts"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name = Column(String)
    last_name = Column(String)
    type = Column(String) # adjuster, agent, realtor, etc.
    email = Column(String)
    phone = Column(String)
    organization = Column(String)
    source = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Activity(Base):
    __tablename__ = "activities"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    deal_id = Column(UUID(as_uuid=True), ForeignKey("deals.id"))
    contact_id = Column(UUID(as_uuid=True), ForeignKey("contacts.id"))
    type = Column(String) # call, email, meeting, note
    content = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Communication(Base):
    __tablename__ = "communications"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    deal_id = Column(UUID(as_uuid=True), ForeignKey("deals.id"))
    contact_id = Column(UUID(as_uuid=True), ForeignKey("contacts.id"))
    direction = Column(String) # inbound, outbound
    channel = Column(String) # sms, call, email
    content = Column(String)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
