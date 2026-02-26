"""
Home Access Center API - Report Card Endpoint
Retrieves student's report card.
"""

from typing import Any, Dict
from src.api.base import BaseHACEndpoint


class ReportCardEndpoint(BaseHACEndpoint):
    """
    Handles /api/report-card endpoint.
    
    Retrieves the student's report card.
    """
    
    def get_report_card(self) -> Dict[str, Any]:
        """
        Get the student's report card.
        
        Returns:
            dict: Report card data (format depends on API response)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("report-card")
