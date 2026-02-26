"""
Tool for retrieving class averages.
"""

from typing import Optional, Dict, Any


TOOL_META = {
    "name": "get_class_averages",
    "description": "Retrieve class averages for a student. Optionally filter by class name.",
    "parameters": {
        "type": "object",
        "properties": {
            "class_name": {
                "type": "string",
                "description": "Optional class name or pattern to filter results"
            }
        }
    }
}


async def execute(client, class_name: Optional[str] = None) -> Dict[str, Any]:
    """
    Execute get_class_averages tool.
    
    Args:
        client: HomeAccessCenterClient instance
        class_name (str, optional): Filter by class name
    
    Returns:
        dict: Response with status and data
    """
    try:
        if class_name:
            # Filter by class name
            all_averages = client.averages.get_class_averages()
            filtered = {
                k: v for k, v in all_averages.items()
                if class_name.lower() in k.lower()
            }
            return {
                "status": "success",
                "data": filtered,
                "count": len(filtered)
            }
        else:
            # Get all averages
            all_averages = client.averages.get_class_averages()
            return {
                "status": "success",
                "data": all_averages,
                "count": len(all_averages)
            }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
