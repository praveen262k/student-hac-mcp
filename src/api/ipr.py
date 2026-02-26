"""
Home Access Center API - IPR (Interim Progress Report) Endpoint
Retrieves Interim Progress Reports.
"""

from typing import Any, Dict
from src.api.base import BaseHACEndpoint


class IPREndpoint(BaseHACEndpoint):
    """
    Handles /api/ipr endpoint.
    
    Retrieves Interim Progress Reports.
    """
    
    def get_ipr(self) -> Dict[str, Any]:
        """
        Get Interim Progress Reports.
        
        Returns:
            dict: IPR data (format depends on API response)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("ipr")
