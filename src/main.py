"""
Entry point for the student companion MCP server.
"""

import os
from dotenv import load_dotenv
from src.mcp_server import create_mcp_server

# Load environment variables from .env file
load_dotenv()


def main():
    """Main entry point for the MCP server."""
    
    # Get credentials
    username = os.getenv("HAC_USERNAME")
    password = os.getenv("HAC_PASSWORD")
    hac_link = os.getenv("HAC_LINK")
    
    if not username or not password:
        print("Error: HAC_USERNAME and HAC_PASSWORD environment variables are required")
        print("Please set them in your .env file or system environment")
        return
    
    # Create and start the server
    try:
        mcp_server = create_mcp_server(username, password, hac_link)
        print("✓ MCP Server started successfully")
        print(f"✓ Available tools: {len(mcp_server.get_tools())}")
        for tool in mcp_server.get_tools():
            print(f"  - {tool['name']}")
        
        # Server would run indefinitely in production
        # For now, just print the available tools
        
    except ValueError as e:
        print(f"Error: {e}")
        return


if __name__ == "__main__":
    main()
