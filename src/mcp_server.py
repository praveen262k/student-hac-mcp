"""
MCP Server for Home Access Center API
Exposes HAC endpoints as MCP tools for Claude.
"""

import os
from dotenv import load_dotenv
from mcp.server import Server
from mcp.types import Tool, TextContent
import json
from src.api.client import HomeAccessCenterClient
from src.tools import get_tool_metadata, get_tool_by_name, TOOLS

# Load environment variables
load_dotenv()

# Initialize MCP server
server = Server("student-companion-hac")


class HACMCPServer:
    """
    MCP Server wrapper for Home Access Center API.
    Converts API methods into MCP tools.
    """
    
    def __init__(self, username: str, password: str, hac_link: str = None):
        """
        Initialize the MCP server with HAC credentials.
        
        Args:
            username (str): HAC username
            password (str): HAC password
            hac_link (str, optional): HAC website link
        """
        self.client = HomeAccessCenterClient(username, password, hac_link)
        self.server = server
        self._register_tools()
    
    def _register_tools(self):
        """Register all available tools with the MCP server."""
        
        # Dynamically register all tools from the tools module
        for tool_module in TOOLS:
            tool_name = tool_module.TOOL_META["name"]
            client = self.client
            
            # Create a tool handler for this tool
            async def make_tool_handler(tool_mod, client_ref):
                async def tool_handler(**kwargs):
                    return await tool_mod.execute(client_ref, **kwargs)
                return tool_handler
            
            # Register the tool with the server
            handler = make_tool_handler(tool_module, client)
            self.server.call_tool()(handler)
    
    def get_tools(self) -> list:
        """
        Get list of available tools for the MCP server.
        
        Returns:
            list: Tool definitions
        """
        return get_tool_metadata()


def create_mcp_server(
    username: str = None,
    password: str = None,
    hac_link: str = None
) -> HACMCPServer:
    """
    Create and initialize the MCP server.
    
    Args:
        username (str, optional): HAC username (defaults to env var HAC_USERNAME)
        password (str, optional): HAC password (defaults to env var HAC_PASSWORD)
        hac_link (str, optional): HAC link (defaults to env var HAC_LINK)
    
    Returns:
        HACMCPServer: Initialized MCP server instance
    
    Raises:
        ValueError: If credentials are not provided or found in environment
    """
    # Use provided values or get from environment
    username = username or os.getenv("HAC_USERNAME")
    password = password or os.getenv("HAC_PASSWORD")
    hac_link = hac_link or os.getenv("HAC_LINK")
    
    if not username or not password:
        raise ValueError(
            "HAC credentials required. Provide username and password, "
            "or set HAC_USERNAME and HAC_PASSWORD environment variables."
        )
    
    return HACMCPServer(username, password, hac_link)


if __name__ == "__main__":
    # This would be called when running the MCP server
    mcp_server = create_mcp_server()
    print("MCP Server initialized successfully")
    print("Available tools:", [t["name"] for t in mcp_server.get_tools()])
