from .base import BaseConnector
from typing import List, Dict, Any
import requests

class MilwaukeeSocrataConnector(BaseConnector):
    def __init__(self, endpoint: str):
        # City of Milwaukee Open Data (Socrata)
        # e.g., Permits: https://data.milwaukee.gov/resource/8p9s-msh8.json
        super().__init__("milwaukee_socrata", f"https://data.milwaukee.gov/resource/{endpoint}.json")

    async def fetch_raw(self, params: Dict[str, Any] = None) -> List[Dict[Dict[str, Any]]]:
        if params is None:
            params = {"$limit": 1000, "$order": "applied_date DESC"}
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        return response.json()

    def normalize(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        normalized = []
        for item in raw_data:
            # Filter for roofing related work if not explicitly filtered in API
            desc = (item.get("work_description") or "").lower()
            if "roof" not in desc:
                continue

            normalized.append({
                "external_permit_id": item.get("permit_number"),
                "address": f"{item.get('street_number', '')} {item.get('street_name', '')} {item.get('street_suffix', '')}".strip(),
                "work_description": item.get("work_description"),
                "permit_type": item.get("permit_type_definition") or item.get("permit_type"),
                "applied_date": item.get("applied_date"),
                "issued_date": item.get("issued_date"),
                "status": item.get("status"),
                "estimated_cost": item.get("estimated_cost"),
                "lat": item.get("latitude"),
                "lng": item.get("longitude")
            })
        return normalized

    async def upsert(self, db: Any, normalized_data: List[Dict[str, Any]]):
        from models import Property, Permit
        from sqlalchemy.future import select
        from geoalchemy2.functions import ST_GeomFromText
        import uuid

        for data in normalized_data:
            # 1. Handle Property
            stmt = select(Property).where(Property.address == data["address"])
            result = await db.execute(stmt)
            prop = result.scalar_one_or_none()

            if not prop:
                prop = Property(
                    id=uuid.uuid4(),
                    address=data["address"],
                    city="Milwaukee",
                    state="WI"
                )
                if data["lat"] and data["lng"]:
                    prop.location = f"POINT({data['lng']} {data['lat']})"
                db.add(prop)
                await db.flush()

            # 2. Handle Permit
            stmt = select(Permit).where(Permit.external_permit_id == data["external_permit_id"])
            result = await db.execute(stmt)
            permit = result.scalar_one_or_none()

            if not permit:
                permit = Permit(
                    id=uuid.uuid4(),
                    property_id=prop.id,
                    external_permit_id=data["external_permit_id"],
                    work_description=data["work_description"],
                    permit_type=data["permit_type"],
                    applied_date=data["applied_date"],
                    issued_date=data["issued_date"],
                    status=data["status"],
                    estimated_cost=data["estimated_cost"]
                )
                db.add(permit)
            else:
                # Update status and dates if they changed
                permit.status = data["status"]
                permit.issued_date = data["issued_date"]
                permit.estimated_cost = data["estimated_cost"]
        
        await db.commit()
