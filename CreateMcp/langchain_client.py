import asyncio
import sys
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools

mcp_server_script = Path(__file__).parent / "mcp_server.py"


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "akhil_server": {
                "command": sys.executable,
                "args": [str(mcp_server_script)],
                "transport": "stdio",
            }
        }
    )

    # Start one persistent MCP session
    async with client.session("akhil_server") as session:
        tools = await load_mcp_tools(session)

        tools_by_name = {tool.name: tool for tool in tools}

        add_result = await tools_by_name["add_numbers"].ainvoke(
            {
                "first_number": 10,
                "second_number": 20,
            }
        )
        print("Addition result:", add_result)

        date_result = await tools_by_name["fetch_date"].ainvoke({})
        print("Date result:", date_result)


if __name__ == "__main__":
    asyncio.run(main())
