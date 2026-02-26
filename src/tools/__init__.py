"""
Tools module for MCP server.
Each tool is in its own file and registered here.
"""

from src.tools import (
    get_class_averages,
    get_average_statistics,
    get_student_name,
    get_student_info,
    get_classes
)

# List of all available tools
TOOLS = [
    get_class_averages,
    get_average_statistics,
    get_student_name,
    get_student_info,
    get_classes
]


def get_tool_metadata() -> list:
    """
    Get metadata for all available tools.
    
    Returns:
        list: List of tool metadata dictionaries
    """
    return [tool.TOOL_META for tool in TOOLS]


def get_tool_by_name(name: str):
    """
    Get tool module by name.
    
    Args:
        name (str): Tool name
    
    Returns:
        module: Tool module, or None if not found
    """
    for tool in TOOLS:
        if tool.TOOL_META["name"] == name:
            return tool
    return None
