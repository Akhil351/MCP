import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.sessions import (
    Connection,
    StreamableHttpConnection,
)


async def main() -> None:
    akhil_connection: StreamableHttpConnection = {
        "transport": "streamable_http",
        "url": "http://localhost:3510/mcp",
    }

    connections: dict[str, Connection] = {
        "akhil_server": akhil_connection,
    }

    client = MultiServerMCPClient(connections)

    # Get MCP tools as LangChain tools
    tools = await client.get_tools()

    print("Available tools:")
    for tool in tools:
        print(f"- {tool.name}")

    tools_by_name = {tool.name: tool for tool in tools}

    # Call add_numbers
    add_result = await tools_by_name["add_numbers"].ainvoke(
        {
            "first_number": 10,
            "second_number": 20,
        }
    )

    print("Addition result:", add_result)

    # Call fetch_date
    date_result = await tools_by_name["fetch_date"].ainvoke({})

    print("Date result:", date_result)


if __name__ == "__main__":
    asyncio.run(main())