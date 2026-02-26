"""
Home Access Center API - Name Endpoint
Retrieves student name.
"""

from src.api.base import BaseHACEndpoint


class NameEndpoint(BaseHACEndpoint):
    """
    Handles /api/name endpoint.
    
    Retrieves the student's name.
    """
    
    def get_name(self) -> str:
        """
        Get the student's name.
        
        Returns:
            str: Student's full name
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        response = self._make_request("name")
        
        # Handle different possible response formats
        if isinstance(response, dict):
            # Try common keys
            for key in ["name", "student_name", "full_name"]:
                if key in response:
                    return response[key]
            # Return the whole dict if no matching key
            return str(response)
        else:
            # If response is a string directly
            return str(response)
