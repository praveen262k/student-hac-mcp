"""
Tool for retrieving student's current classes.
"""

from typing import Dict, Any


TOOL_META = {
    "name": "get_classes",
    "description": "Get all classes the student is currently enrolled in",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}


async def execute(client) -> Dict[str, Any]:
    """
    Execute get_classes tool.
    
    Args:
        client: HomeAccessCenterClient instance
    
    Returns:
        dict: Response with status and classes
    """
    try:
        classes = client.classes.get_classes()
        return {
            "status": "success",
            "data": classes,
            "count": client.classes.get_class_count()
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
