from abc import ABC, abstractmethod
from typing import List, Dict, Any
import requests

class BaseConnector(ABC):
    def __init__(self, name: str, base_url: str):
        self.name = name
        self.base_url = base_url

    @abstractmethod
    async def fetch_raw(self, params: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def normalize(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    async def upsert(self, db: Any, normalized_data: List[Dict[str, Any]]):
        pass

    async def health_check(self) -> bool:
        try:
            response = requests.get(self.base_url, timeout=10)
            return response.status_code == 200
        except Exception:
            return False
