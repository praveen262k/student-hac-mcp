"""
Base class for Home Access Center API endpoints.
Handles authentication, request formatting, and error handling.
"""

import requests
from typing import Optional, Dict, Any
from urllib.parse import urlencode


class BaseHACEndpoint:
    """
    Base class for all HAC API endpoints.
    
    Attributes:
        base_url (str): Base URL for the HAC API
        hac_link (str): Link to the HAC website (default: KatyISD)
        username (str): HAC username
        password (str): HAC password
    """
    
    BASE_API_URL = "https://homeaccesscenterapi.vercel.app/api"
    DEFAULT_HAC_LINK = "https://homeaccess.katyisd.org"
    
    def __init__(
        self,
        username: str,
        password: str,
        hac_link: Optional[str] = None
    ):
        """
        Initialize HAC API endpoint.
        
        Args:
            username (str): HAC username (required)
            password (str): HAC password (required)
            hac_link (str, optional): HAC website link. Defaults to KatyISD.
        
        Raises:
            ValueError: If username or password is empty
        """
        if not username or not password:
            raise ValueError("Username and password are required")
        
        self.username = username
        self.password = password
        self.hac_link = hac_link or self.DEFAULT_HAC_LINK
    
    def _build_request_url(self, endpoint: str, params: Optional[Dict[str, str]] = None) -> str:
        """
        Build the full API request URL with authentication parameters.
        
        Args:
            endpoint (str): API endpoint (e.g., "averages", "classes")
            params (dict, optional): Additional query parameters
        
        Returns:
            str: Full URL with query parameters
        """
        url = f"{self.BASE_API_URL}/{endpoint}"
        
        # Build query parameters with authentication
        query_params = {
            "link": self.hac_link,
            "user": self.username,
            "pass": self.password
        }
        
        # Add any additional parameters
        if params:
            query_params.update(params)
        
        # Append query string
        return f"{url}?{urlencode(query_params)}"
    
    def _make_request(
        self,
        endpoint: str,
        params: Optional[Dict[str, str]] = None,
        timeout: int = 10
    ) -> Dict[str, Any]:
        """
        Make a GET request to the HAC API.
        
        Args:
            endpoint (str): API endpoint
            params (dict, optional): Additional query parameters
            timeout (int): Request timeout in seconds
        
        Returns:
            dict: Parsed JSON response
        
        Raises:
            requests.exceptions.RequestException: Network errors
            ValueError: Invalid credentials or API errors
        """
        url = self._build_request_url(endpoint, params)
        
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            
            data = response.json()
            
            # Check for API error responses
            if isinstance(data, dict) and "error" in data:
                raise ValueError(f"API Error: {data['error']}")
            
            return data
        
        except requests.exceptions.Timeout:
            raise TimeoutError(f"Request to {endpoint} timed out after {timeout} seconds")
        except requests.exceptions.ConnectionError:
            raise ConnectionError(f"Failed to connect to HAC API")
        except requests.exceptions.HTTPError as e:
            if response.status_code == 401:
                raise ValueError("Invalid HAC credentials (username/password)")
            elif response.status_code == 404:
                raise ValueError(f"API endpoint not found: {endpoint}")
            else:
                raise ValueError(f"HTTP {response.status_code}: {str(e)}")
        except ValueError as e:
            raise ValueError(f"Invalid response format: {str(e)}")
