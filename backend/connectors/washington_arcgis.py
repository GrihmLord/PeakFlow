from .base import BaseConnector
from typing import List, Dict, Any
import requests

class WashingtonArcGISConnector(BaseConnector):
    def __init__(self, layer_id: int = 0):
        # Washington County ArcGIS Hub / GeoServices
        # e.g., https://gisdata.washcowisco.gov/
        base = "https://services1.arcgis.com/83pSXPsz0T9vBv16/arcgis/rest/services/Tax_Parcel_Viewer/FeatureServer"
        super().__init__("washington_arcgis", f"{base}/{layer_id}/query")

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
                "parcel_id": attrs.get("PIN"),
                "address": attrs.get("SITEADR"),
                "owner": attrs.get("OWNERNAME"),
                "zip": attrs.get("SITEZIP")
            })
        return normalized

    async def upsert(self, normalized_data: List[Dict[str, Any]]):
        pass
