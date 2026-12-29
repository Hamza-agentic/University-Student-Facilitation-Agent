
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# MCP server file location
SERVER_PATH = Path(__file__).resolve().parent / "mcp_server.py"


async def run_mcp_client():
    """Connect to University MCP Server and execute its tools."""

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
        env=None
    )

    print("\nConnecting to University MCP Server...")

    try:
        async with stdio_client(server_params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:

                # Initialize MCP connection
                await session.initialize()

                print("MCP Server connected successfully!")

                # List available tools
                tools_result = await session.list_tools()

                print("\nAVAILABLE MCP TOOLS")

                for tool in tools_result.tools:
                    print(f"- {tool.name}: {tool.description}")

                # Test 1: Get student
                print("\nTEST 1: GET STUDENT")

                student_result = await session.call_tool(
                    "get_student",
                    arguments={"student_id": "S101"}
                )

                print(student_result.content)

                # Test 2: Get course
                print("\nTEST 2: GET COURSE")

                course_result = await session.call_tool(
                    "get_course",
                    arguments={"course_id": "CS401"}
                )

                print(course_result.content)

                # Test 3: Check prerequisites
                print("\nTEST 3: CHECK PREREQUISITES")

                prerequisite_result = await session.call_tool(
                    "check_prerequisites",
                    arguments={"student_id": "S101", "course_id": "CS401"}
                )

                print(prerequisite_result.content)

                print("\nMCP CLIENT TEST COMPLETED!")

    except Exception as error:
        print("\nMCP CLIENT ERROR:")
        print(error)


if __name__ == "__main__":
    asyncio.run(run_mcp_client())
