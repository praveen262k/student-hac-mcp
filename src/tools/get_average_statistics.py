"""
Tool for retrieving class average statistics.
"""

from typing import Dict, Any


TOOL_META = {
    "name": "get_average_statistics",
    "description": "Get statistics about class averages (min, max, mean, count)",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}


async def execute(client) -> Dict[str, Any]:
    """
    Execute get_average_statistics tool.
    
    Args:
        client: HomeAccessCenterClient instance
    
    Returns:
        dict: Response with status and statistics
    """
    try:
        stats = client.averages.get_average_statistics()
        return {
            "status": "success",
            "data": stats
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
