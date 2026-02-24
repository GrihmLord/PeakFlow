from .base import BaseConnector
from typing import List, Dict, Any
import requests

class OzaukeeLandInfoConnector(BaseConnector):
    def __init__(self, layer_id: int = 0):
        # Ozaukee County Land Information
        # Using a generic ArcGIS REST pattern common for WI counties if specific hub not found
        base = "https://gis.co.ozaukee.wi.us/arcgis/rest/services/Public/Parcel_Viewer/MapServer"
        super().__init__("ozaukee_landinfo", f"{base}/{layer_id}/query")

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
            normalized.append({
                "parcel_id": attrs.get("PARCEL_ID"),
                "address": attrs.get("SITE_ADDRESS"),
                "owner": attrs.get("OWNER_NAME"),
                "city": attrs.get("SITE_CITY")
            })
        return normalized

    async def upsert(self, normalized_data: List[Dict[str, Any]]):
        pass
