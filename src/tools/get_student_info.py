"""
Tool for retrieving student information.
"""

from typing import Dict, Any


TOOL_META = {
    "name": "get_student_info",
    "description": "Get student information including ID, grade level, and other details",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}


async def execute(client) -> Dict[str, Any]:
    """
    Execute get_student_info tool.
    
    Args:
        client: HomeAccessCenterClient instance
    
    Returns:
        dict: Response with status and student info
    """
    try:
        info = client.info.get_student_info()
        return {
            "status": "success",
            "data": info
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
