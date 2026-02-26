"""
Home Access Center API - Assignments Endpoint
Retrieves student's assignments and homework.
"""

from typing import Any, Dict
from src.api.base import BaseHACEndpoint


class AssignmentsEndpoint(BaseHACEndpoint):
    """
    Handles /api/assignments endpoint.
    
    Retrieves assignment and homework information.
    """
    
    def get_assignments(self) -> Dict[str, Any]:
        """
        Get all assignments for the student.
        
        Returns:
            dict: Assignment data (format depends on API response)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("assignments")
