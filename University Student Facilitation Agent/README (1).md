# University Student Facilitation Agent

A small Python agent that checks whether a student can register for a course. It uses rule-based planning, replanning, a dependency graph (DAG) and an MCP server/client. Data comes from local JSON files.

## Features
- Checks prerequisites, registration holds and course availability
- Shows forward and backward planning
- Suggests eligible alternatives when a course is unavailable (replanning)
- Validates the task dependency graph and detects cycles
- Exposes university data through MCP tools, a resource and a prompt

## Project structure
```
app/
  main.py              Registration agent and 4 test cases
  environment.py       Loads the JSON data
  planner.py           Task plan, forward and backward planning
  replanner.py         Alternative course search
  dependency_graph.py  DAG and cycle detection (networkx)
  mcp_server.py        MCP server
  mcp_client.py        MCP client test
  requirements.txt     Dependencies
data/
  students.json, courses.json, policies.json
```

## Setup (Windows PowerShell, from the project root)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install networkx "mcp<2"
```
Use `mcp<2`: this code imports `FastMCP`, which mcp 2.x no longer provides.

## Run
```powershell
python -m app.main              # registration agent
python -m app.dependency_graph  # DAG demo
python -m app.mcp_client        # MCP client and server
```
Use `python -m`; `main.py` uses relative imports.

## Test cases
| Student | Course | Result |
|---------|--------|--------|
| S101 | CS401 | Eligible |
| S102 | CS401 | Missing prerequisite CS301 |
| S103 | CS401 | Blocked by registration hold |
| S101 | CS402 | Unavailable; suggests CS401 |

## Known issue
The MCP client connects and lists the tools, but the three tool calls fail: `mcp_server.py` looks for data in `app/data/`, while the files are in `data/`. To fix it, change this line in `app/mcp_server.py`:
```python
BASE = Path(__file__).resolve().parent.parent / "data"
```
