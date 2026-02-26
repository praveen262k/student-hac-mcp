# Student Companion - MCP Server

## Overview

A Python MCP (Model Control Protocol) server that exposes student data from the Home Access Center (HAC) API to Claude AI. This allows Claude to access student grades, class information, and academic data through structured tools.

## Architecture

```
student-companion/
├── src/
│   ├── api/                    # Pure Python HAC API client (NO MCP dependencies)
│   │   ├── __init__.py
│   │   ├── base.py            # Base class with authentication & request logic
│   │   ├── averages.py        # /api/averages endpoint
│   │   ├── classes.py         # /api/classes endpoint
│   │   ├── name.py            # /api/name endpoint
│   │   ├── info.py            # /api/info endpoint
│   │   ├── transcript.py      # /api/transcript endpoint
│   │   ├── ipr.py             # /api/ipr endpoint
│   │   ├── report_card.py     # /api/report-card endpoint
│   │   ├── assignments.py     # /api/assignments endpoint
│   │   ├── rank.py            # /api/rank endpoint
│   │   └── client.py          # Main HAC client (combines all endpoints)
│   ├── tools/                  # MCP Tool implementations
│   │   ├── __init__.py         # Tool registry
│   │   ├── get_class_averages.py
│   │   ├── get_average_statistics.py
│   │   ├── get_student_name.py
│   │   ├── get_student_info.py
│   │   └── get_classes.py
│   ├── mcp_server.py          # MCP wrapper (uses API client & tools)
│   ├── main.py                # Entry point
│   └── __init__.py
├── requirements.txt           # Python dependencies
├── .env.example               # Environment variables template
└── README.md
```

## Layer Architecture

### Layer 1: Pure Python API (`src/api/`)
- **No MCP dependencies** - can be used independently
- Only uses `requests` library for HTTP calls
- Each API endpoint has its own module
- Base class handles authentication, request building, error handling
- Example: `AveragesEndpoint`, `ClassesEndpoint`, etc.

### Layer 2: MCP Tool Implementations (`src/tools/`)
- Individual tool files (one per tool)
- Each tool has metadata and an async `execute()` function
- Tools import and use the API client
- Easy to add new tools without modifying server code

### Layer 3: MCP Server Wrapper (`src/mcp_server.py`)
- Imports the `mcp` library
- Imports tools from `src/tools/`
- Dynamically registers tools with MCP server
- Provides error handling and response formatting

### Layer 4: Entry Point (`src/main.py`)
- Loads credentials from `.env`
- Initializes and starts the MCP server
- Displays available tools

## Home Access Center API Endpoints

The API provides access to 9 different student data endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/averages` | `get_class_averages()` | Class averages |
| `/api/classes` | `get_classes()` | Current class enrollments |
| `/api/name` | `get_name()` | Student name |
| `/api/info` | `get_student_info()` | Student information (ID, grade, etc.) |
| `/api/transcript` | `get_transcript()` | Academic transcript |
| `/api/ipr` | `get_ipr()` | Interim Progress Reports |
| `/api/report-card` | `get_report_card()` | Report card |
| `/api/assignments` | `get_assignments()` | Assignments & homework |
| `/api/rank` | `get_rank()` | Class ranking |

## MCP Tools

Currently implemented MCP tools:

1. **`get_class_averages`** - Get class averages (with optional filtering)
2. **`get_average_statistics`** - Get min/max/mean/count of averages
3. **`get_student_name`** - Get student name
4. **`get_student_info`** - Get student information
5. **`get_classes`** - Get enrolled classes

More tools can be added by creating new files in `src/tools/`.

### Adding a New Tool

1. Create a new file in `src/tools/`:
```python
# src/tools/my_new_tool.py

TOOL_META = {
    "name": "my_new_tool",
    "description": "Description of what this tool does",
    "parameters": {
        "type": "object",
        "properties": {
            "param1": {
                "type": "string",
                "description": "Description of param1"
            }
        }
    }
}

async def execute(client, param1=None):
    """
    Execute my_new_tool.
    
    Args:
        client: HomeAccessCenterClient instance
        param1: Tool parameter
    
    Returns:
        dict: Response with status and data
    """
    try:
        # Use client to call API methods
        result = client.averages.get_class_averages()
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
```

2. Add the import to `src/tools/__init__.py`:
```python
from src.tools import my_new_tool

TOOLS = [
    # ... existing tools ...
    my_new_tool
]
```

3. The tool will automatically be registered with the MCP server!

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your HAC credentials
HAC_USERNAME=your_username
HAC_PASSWORD=your_password
HAC_LINK=https://homeaccess.katyisd.org  # optional, defaults to KatyISD
```

## Authentication

The HAC API requires three authentication parameters:
- **HAC_USERNAME**: Your HAC login username (e.g., `D1234567`)
- **HAC_PASSWORD**: Your HAC login password
- **HAC_LINK**: (optional) Your school's HAC URL (defaults to KatyISD)

These are passed as query parameters in API requests.

## Usage

### Using the Pure Python API Client

```python
from src.api.client import HomeAccessCenterClient

# Create client
client = HomeAccessCenterClient("username", "password")

# Get class averages
averages = client.averages.get_class_averages()
print(averages)

# Get specific class average
algebra_avg = client.averages.get_class_average_by_name("ALG 1")
print(f"Algebra Average: {algebra_avg}")

# Get average statistics
stats = client.averages.get_average_statistics()
print(f"GPA Average: {stats['mean']}")

# Get student name
name = client.name.get_name()
print(f"Student: {name}")

# Get student info
info = client.info.get_student_info()
print(info)
```

### Running the MCP Server

```bash
python -m src.main
```

This will:
1. Load credentials from `.env`
2. Initialize the HAC API client
3. Create and start the MCP server
4. Register all available tools

## Error Handling

The API client provides robust error handling:

```python
try:
    averages = client.averages.get_class_averages()
except ValueError as e:
    print(f"Invalid credentials: {e}")
except ConnectionError as e:
    print(f"Connection error: {e}")
except TimeoutError as e:
    print(f"Request timed out: {e}")
```

## Response Formats

### Successful Response
```json
{
  "status": "success",
  "data": {
    "1234A - ALG 1": "93",
    "4239A - ENG 1 KAP": "97"
  },
  "count": 2
}
```

### Error Response
```json
{
  "status": "error",
  "error": "Invalid HAC credentials (username/password)"
}
```

## API Base URL

- **API Endpoint**: `https://homeaccesscenterapi.vercel.app/api/`
- **Default HAC Link**: `https://homeaccess.katyisd.org`

## Dependencies

- **requests** - HTTP library for API calls
- **mcp** - Anthropic's Model Control Protocol library
- **python-dotenv** - Environment variable management

## Future Enhancements

- [ ] Caching layer to reduce API calls
- [ ] Rate limiting and retry logic
- [ ] Additional MCP tools for other endpoints
- [ ] Grade notification alerting
- [ ] Assignment due date reminders
- [ ] GPA trend analysis

## License

MIT License

## Disclaimer

This project is for educational purposes. Ensure you have permission to access and use the Home Access Center API. Keep your credentials secure and never commit them to version control.
