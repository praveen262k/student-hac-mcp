"""
Home Access Center API - Averages Endpoint
Retrieves class averages for a student.
"""

from typing import Optional, Dict, List
from src.api.base import BaseHACEndpoint


class AveragesEndpoint(BaseHACEndpoint):
    """
    Handles /api/averages endpoint.
    
    Retrieves the current class averages for a student.
    """
    
    def get_class_averages(self) -> Dict[str, str]:
        """
        Get all class averages for the student.
        
        Returns:
            dict: Dictionary with class names as keys and averages as values
                  Example: {"1234A - ALG 1": "93", "4239A - ENG 1 KAP": "97"}
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        return self._make_request("averages")
    
    def get_class_average_by_name(self, class_name: str) -> Optional[str]:
        """
        Get the average for a specific class by name (partial match).
        
        Args:
            class_name (str): Class name or partial name to search for
        
        Returns:
            str: The average for the matching class, or None if not found
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        all_averages = self.get_class_averages()
        
        # Case-insensitive search
        class_name_lower = class_name.lower()
        
        for class_full_name, average in all_averages.items():
            if class_name_lower in class_full_name.lower():
                return average
        
        return None
    
    def filter_averages_by_pattern(self, pattern: str) -> Dict[str, str]:
        """
        Filter class averages by a pattern.
        
        Args:
            pattern (str): Pattern to match class names against (case-insensitive)
        
        Returns:
            dict: Filtered classes and their averages
        
        Raises:
            ValueError: If credentials are invalid
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        all_averages = self.get_class_averages()
        pattern_lower = pattern.lower()
        
        return {
            class_name: average
            for class_name, average in all_averages.items()
            if pattern_lower in class_name.lower()
        }
    
    def get_average_statistics(self) -> Dict[str, float]:
        """
        Calculate statistics about class averages.
        
        Returns:
            dict: Contains 'min', 'max', 'mean', 'count'
        
        Raises:
            ValueError: If credentials are invalid or no classes found
            ConnectionError: If unable to connect to API
            TimeoutError: If request times out
        """
        all_averages = self.get_class_averages()
        
        if not all_averages:
            raise ValueError("No class averages found")
        
        # Convert string averages to floats
        numeric_averages: List[float] = []
        for average_str in all_averages.values():
            try:
                numeric_averages.append(float(average_str))
            except ValueError:
                continue
        
        if not numeric_averages:
            raise ValueError("No numeric averages found")
        
        return {
            "min": min(numeric_averages),
            "max": max(numeric_averages),
            "mean": sum(numeric_averages) / len(numeric_averages),
            "count": len(numeric_averages)
        }
