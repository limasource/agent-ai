import httpx
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


async def call_external_api(url: str, method: str = "GET", params: Dict = None) -> Any:
    """Call external HTTP APIs safely."""
    
    allowed_methods = ["GET", "POST"]
    if method.upper() not in allowed_methods:
        raise ValueError(f"Method {method} not allowed")
    
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            if method.upper() == "GET":
                response = await client.get(url, params=params)
            else:
                response = await client.post(url, json=params)
            
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"HTTP request failed: {e}")
            return {"error": str(e)}


async def get_placeholder_data() -> Dict:
    """Example: fetch data from a placeholder API."""
    return await call_external_api("https://jsonplaceholder.typicode.com/posts/1")

