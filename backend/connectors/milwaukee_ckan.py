from .base import BaseConnector
from typing import List, Dict, Any
import requests

class MilwaukeeCKANConnector(BaseConnector):
    def __init__(self):
        # City of Milwaukee Open Data (CKAN)
        # Building Permits package: buildingpermits
        self.package_id = "buildingpermits"
        self.resource_id = None
        super().__init__("milwaukee_ckan", "https://data.milwaukee.gov/api/3/action")

    async def _get_resource_id(self) -> str:
        if self.resource_id:
            return self.resource_id
        
        url = f"{self.base_url}/package_show?id={self.package_id}"
        response = requests.get(url)
        response.raise_for_status()
        resources = response.json().get("result", {}).get("resources", [])
        for res in resources:
            if res.get("datastore_active"):
                self.resource_id = res.get("id")
                return self.resource_id
        raise Exception("No active DataStore resource found in buildingpermits package")

    async def fetch_raw(self, params: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        rid = await self._get_resource_id()
        search_url = f"{self.base_url}/datastore_search"
        
        all_records = []
        limit = 500
        offset = 0
        
        print(f"Starting full fetch from Milwaukee CKAN...")
        while True:
            current_params = {
                "resource_id": rid,
                "limit": limit,
                "offset": offset,
            }
            if params:
                current_params.update(params)
                
            response = requests.get(search_url, params=current_params)
            response.raise_for_status()
            
            result = response.json().get("result", {})
            records = result.get("records", [])
            total = result.get("total", 0)
            
            all_records.extend(records)
            print(f"  Progress: {len(all_records)} / {total}")
            
            if len(all_records) >= total or not records:
                break
                
            offset += limit
                
        return all_records

    def normalize(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        from datetime import datetime
        from decimal import Decimal
        print(f"Normalizing and filtering {len(raw_data)} records for roofing leads...")
        normalized = []
        keywords = ["ROOF", "SHINGLE", "SOFFIT", "FASCIA", "GUTTER"]
        
        def safe_date(date_str):
            if not date_str: return None
            try:
                # Milwaukee CKAN dates are usually ISO or YYYY-MM-DD
                return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            except ValueError:
                try:
                    return datetime.strptime(date_str[:10], "%Y-%m-%d")
                except:
                    return None

        def safe_decimal(val):
            if val is None: return None
            try:
                return Decimal(str(val))
            except:
                return None

        for item in raw_data:
            desc = (item.get("work_description") or "").upper()
            if not any(kw in desc for kw in keywords):
                continue
            if not item.get("permit_number") or not item.get("street_name"):
                continue

            normalized.append({
                "external_permit_id": item.get("permit_number"),
                "address": f"{item.get('street_number', '')} {item.get('street_name', '')} {item.get('street_suffix', '')}".strip(),
                "work_description": item.get("work_description"),
                "permit_type": item.get("permit_type_definition") or item.get("permit_type") or "ROOFING",
                "applied_date": safe_date(item.get("applied_date")),
                "issued_date": safe_date(item.get("issued_date")),
                "status": item.get("status"),
                "estimated_cost": safe_decimal(item.get("estimated_cost")),
                "lat": item.get("latitude"),
                "lng": item.get("longitude")
            })
        
        print(f"Found {len(normalized)} relevant roofing leads.")
        return normalized

    async def upsert(self, db: Any, normalized_data: List[Dict[str, Any]]):
        from models import Property, Permit
        from sqlalchemy.future import select
        import uuid

        print(f"Upserting {len(normalized_data)} leads to database...")
        for i, data in enumerate(normalized_data):
            if not data["address"]:
                continue
                
            # 1. Handle Property
            stmt = select(Property).where(Property.address == data["address"])
            result = await db.execute(stmt)
            prop = result.scalar_one_or_none()
            
            if i == 0:
                print(f"DEBUG: Record 0 address: {data['address']}")
                print(f"DEBUG: Property found: {prop} (Type: {type(prop)})")

            if not prop:
                prop = Property(
                    id=uuid.uuid4(),
                    address=data["address"],
                    city="Milwaukee",
                    state="WI"
                )
                if data["lat"] and data["lng"]:
                    try:
                        prop.location = f"POINT({data['lng']} {data['lat']})"
                    except Exception:
                        pass
                db.add(prop)
                await db.flush()

            # 2. Handle Permit
            stmt = select(Permit).where(Permit.external_permit_id == data["external_permit_id"])
            result = await db.execute(stmt)
            permit = result.scalar_one_or_none()
            
            if i == 0:
                print(f"DEBUG: Permit ID: {data['external_permit_id']}")
                print(f"DEBUG: Permit found: {permit} (Type: {type(permit)})")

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
                await db.flush()
            else:
                permit.status = data["status"]
                permit.issued_date = data["issued_date"]
                permit.estimated_cost = data["estimated_cost"]
            
            if i % 10 == 0:
                print(f"  Processed {i}/{len(normalized_data)}... Session new objects: {len(db.new)}")
        
        print("Database upsert loop finished.")
