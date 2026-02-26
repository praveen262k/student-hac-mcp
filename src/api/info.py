"""
Home Access Center API - Info Endpoint
Retrieves student information (name, ID, etc.).
"""

from typing import Any, Dict
from src.api.base import BaseHACEndpoint


class InfoEndpoint(BaseHACEndpoint):
    """
    Handles /api/info endpoint.
    
    Retrieves detailed student information.
    """
    
    def get_student_info(self) -> Dict[str, Any]:
        """
        Get all student information.
        
        Returns:
            dict: Student information (may include name, ID, grade level, etc.)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("info")
    
    def get_student_id(self) -> str:
        """
        Get the student's ID.
        
        Returns:
            str: Student ID
        
        Raises:
            ValueError: If credentials are invalid or ID not found
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        info = self.get_student_info()
        
        # Try common keys for student ID
        for key in ["id", "student_id", "studentid", "stu_id"]:
            if isinstance(info, dict) and key in info:
                return str(info[key])
        
        raise ValueError("Student ID not found in response")
