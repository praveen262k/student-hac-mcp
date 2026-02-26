"""
Home Access Center API - Rank Endpoint
Retrieves student's class ranking.
"""

from typing import Any, Dict
from src.api.base import BaseHACEndpoint


class RankEndpoint(BaseHACEndpoint):
    """
    Handles /api/rank endpoint.
    
    Retrieves the student's class ranking information.
    """
    
    def get_rank(self) -> Dict[str, Any]:
        """
        Get the student's class ranking.
        
        Returns:
            dict: Ranking data (format depends on API response)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("rank")
