from .base import BaseConnector
from typing import List, Dict, Any
import requests
from datetime import datetime
from decimal import Decimal
import uuid

class NationalSocrataConnector(BaseConnector):
    def __init__(self, name: str, domain: str, dataset_id: str, city: str, state: str, mappings: Dict[str, str]):
        super().__init__(name, f"https://{domain}/resource/{dataset_id}.json")
        self.city = city
        self.state = state
        self.mappings = mappings

    async def fetch_raw(self, params: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        all_records = []
        limit = 500
        offset = 0
        
        print(f"Starting fetch from Socrata ({self.city})...")
        while True:
            current_params = {
                "$limit": limit,
                "$offset": offset,
                "$order": f"{self.mappings.get('date_field', ':id')} DESC"
            }
            if params:
                current_params.update(params)
                
            try:
                response = requests.get(self.base_url, params=current_params)
                response.raise_for_status()
                records = response.json()
                
                if not records:
                    break
                    
                all_records.extend(records)
                print(f"  [{self.city}] Fetched {len(all_records)} total...")
                
                if len(records) < limit:
                    break
                    
                offset += limit
                
                # Limit to 1000 for realistic sync times & avoiding API limits
                if offset >= 1000:
                    break
            except Exception as e:
                print(f"Error fetching from Socrata ({self.city}): {e}")
                break
                
        return all_records

    def normalize(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        from datetime import datetime
        from decimal import Decimal
        print(f"[{self.city}] Normalizing and filtering {len(raw_data)} records...")
        normalized = []
        
        # We will dynamically map based on self.mappings
        m = self.mappings
        keywords = ["ROOF", "SHINGLE", "SOFFIT", "FASCIA", "GUTTER"]
        
        def safe_date(date_str):
            if not date_str: return None
            try: return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            except: return None

        def safe_decimal(val):
            if val is None: return None
            try: return Decimal(str(val))
            except: return None

        for item in raw_data:
            # Construct address
            addr_parts = [item.get(part, "") for part in m.get('address_fields', [])]
            address = " ".join([str(p).strip() for p in addr_parts if p]).strip()
            
            # Extract description
            desc_field = m.get('description_field')
            desc = (item.get(desc_field) or "") if desc_field else "ROOFING PERMIT (Auto-Classified)"
            desc_upper = desc.upper()
            
            permit_id = item.get(m['id_field'])
            
            # Simple keyword matching if description exists, otherwise accept if type matches 'ROOF' natively
            is_roofing = False
            if desc_field and desc:
                if any(kw in desc_upper for kw in keywords):
                    is_roofing = True
            else:
                # If no desc field, rely on permit type 
                ptype = str(item.get(m.get('type_field', ''))).upper()
                if any(kw in ptype for kw in keywords) or "ROOF" in self.name.upper():
                    is_roofing = True
                    desc = f"{self.city} Permit: {ptype}"

            if not is_roofing:
                continue

            if not address or not permit_id:
                continue

            lat = item.get(m.get('lat_field', 'latitude'))
            lng = item.get(m.get('lng_field', 'longitude'))
            
            normalized.append({
                "external_permit_id": str(permit_id),
                "address": address,
                "city": self.city,
                "state": self.state,
                "work_description": desc,
                "permit_type": item.get(m.get('type_field', '')),
                "applied_date": safe_date(item.get(m.get('date_field', ''))),
                "issued_date": safe_date(item.get(m.get('issue_date_field', ''))),
                "status": item.get(m.get('status_field', '')) or "ISSUED",
                "estimated_cost": safe_decimal(item.get(m.get('cost_field', '0'))),
                "lat": lat,
                "lng": lng
            })
        
        print(f"[{self.city}] Found {len(normalized)} relevant roofing leads.")
        return normalized

    async def upsert(self, db: Any, normalized_data: List[Dict[str, Any]]):
        from models import Property, Permit
        from sqlalchemy.future import select
        import uuid

        print(f"[{self.city}] Upserting {len(normalized_data)} leads to database...")
        for i, data in enumerate(normalized_data):
            # 1. Handle Property
            stmt = select(Property).where(Property.address == data["address"], Property.city == data["city"], Property.state == data["state"])
            result = await db.execute(stmt)
            prop = result.scalar_one_or_none()

            if not prop:
                prop = Property(
                    id=uuid.uuid4(),
                    address=data["address"],
                    city=data["city"],
                    state=data["state"]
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
        
        print(f"[{self.city}] Database upsert complete.")
