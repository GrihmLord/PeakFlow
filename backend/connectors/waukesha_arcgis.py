from .base import BaseConnector
from typing import List, Dict, Any
import requests

class WaukeshaArcGISConnector(BaseConnector):
    def __init__(self, layer_id: int = 0):
        # Waukesha County ArcGIS FeatureServer
        # e.g., Tax Parcels: https://gis.waukeshacounty.gov/host/rest/services/Web_Tax_Parcel/FeatureServer/0/query
        base = "https://gis.waukeshacounty.gov/host/rest/services/Web_Tax_Parcel/FeatureServer"
        super().__init__("waukesha_arcgis", f"{base}/{layer_id}/query")

    async def fetch_raw(self, params: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        default_params = {
            "where": "1=1",
            "outFields": "*",
            "f": "json",
            "resultRecordCount": 100
        }
        if params:
            default_params.update(params)
        
        response = requests.get(self.base_url, params=default_params)
        response.raise_for_status()
        data = response.json()
        return data.get("features", [])

    def normalize(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        normalized = []
        for feature in raw_data:
            attrs = feature.get("attributes", {})
            geom = feature.get("geometry", {})
            normalized.append({
                "parcel_id": attrs.get("PARCEL_ID"),
                "address": attrs.get("SITE_ADDRESS"),
                "owner": attrs.get("OWNER_NAME"),
                "geometry": geom
            })
        return normalized

    async def upsert(self, normalized_data: List[Dict[str, Any]]):
        # TODO: Implement database upsert logic using SQLAlchemy
        pass
