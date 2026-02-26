"""
Home Access Center API Client
Main client that combines all endpoints into a single interface.
"""

from typing import Optional
from src.api.averages import AveragesEndpoint
from src.api.classes import ClassesEndpoint
from src.api.name import NameEndpoint
from src.api.info import InfoEndpoint
from src.api.transcript import TranscriptEndpoint
from src.api.ipr import IPREndpoint
from src.api.report_card import ReportCardEndpoint
from src.api.assignments import AssignmentsEndpoint
from src.api.rank import RankEndpoint


class HomeAccessCenterClient:
    """
    Main client for Home Access Center API.
    
    Combines all endpoints (averages, classes, name, info, transcript, ipr, 
    report_card, assignments, rank) into a single interface.
    
    Example:
        >>> client = HomeAccessCenterClient("username", "password")
        >>> averages = client.averages.get_class_averages()
        >>> name = client.name.get_name()
    """
    
    def __init__(
        self,
        username: str,
        password: str,
        hac_link: Optional[str] = None
    ):
        """
        Initialize the HAC API client.
        
        Args:
            username (str): HAC username (required)
            password (str): HAC password (required)
            hac_link (str, optional): HAC website link. Defaults to KatyISD.
        
        Raises:
            ValueError: If username or password is empty
        """
        # Initialize all endpoints with shared credentials
        self.averages = AveragesEndpoint(username, password, hac_link)
        self.classes = ClassesEndpoint(username, password, hac_link)
        self.name = NameEndpoint(username, password, hac_link)
        self.info = InfoEndpoint(username, password, hac_link)
        self.transcript = TranscriptEndpoint(username, password, hac_link)
        self.ipr = IPREndpoint(username, password, hac_link)
        self.report_card = ReportCardEndpoint(username, password, hac_link)
        self.assignments = AssignmentsEndpoint(username, password, hac_link)
        self.rank = RankEndpoint(username, password, hac_link)
