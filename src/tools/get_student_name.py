"""
Tool for retrieving student name.
"""

from typing import Dict, Any


TOOL_META = {
    "name": "get_student_name",
    "description": "Get the student's name",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}


async def execute(client) -> Dict[str, Any]:
    """
    Execute get_student_name tool.
    
    Args:
        client: HomeAccessCenterClient instance
    
    Returns:
        dict: Response with status and student name
    """
    try:
        name = client.name.get_name()
        return {
            "status": "success",
            "data": {"name": name}
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
