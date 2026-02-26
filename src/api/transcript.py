"""
Home Access Center API - Transcript Endpoint
Retrieves student's academic transcript.
"""

from typing import Any, Dict
from src.api.base import BaseHACEndpoint


class TranscriptEndpoint(BaseHACEndpoint):
    """
    Handles /api/transcript endpoint.
    
    Retrieves the student's academic transcript.
    """
    
    def get_transcript(self) -> Dict[str, Any]:
        """
        Get the student's academic transcript.
        
        Returns:
            dict: Transcript data (format depends on API response)
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("transcript")
