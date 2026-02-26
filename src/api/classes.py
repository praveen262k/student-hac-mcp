"""
Home Access Center API - Classes Endpoint
Retrieves student's current class enrollments.
"""

from typing import List, Dict, Any, Union
from src.api.base import BaseHACEndpoint


class ClassesEndpoint(BaseHACEndpoint):
    """
    Handles /api/classes endpoint.
    
    Retrieves information about classes the student is enrolled in.
    """
    
    def get_classes(self) -> Union[Dict[str, Any], List[Any]]:
        """
        Get all classes for the student.
        
        Returns:
            dict or list: Class information (format depends on API response)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("classes")
    
    def get_class_count(self) -> int:
        """
        Get the total number of classes the student is enrolled in.
        
        Returns:
            int: Number of classes
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        classes = self.get_classes()
        
        if isinstance(classes, dict):
            return len(classes)
        else:
            return len(classes) if classes else 0
