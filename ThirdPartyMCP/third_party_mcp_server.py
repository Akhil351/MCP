import asyncio
import os

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.sessions import (
    Connection,
    StreamableHttpConnection,
)

load_dotenv()


async def main() -> None:
    tavily_connection: StreamableHttpConnection = {
        "transport": "streamable_http",
        "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={os.getenv('TAVILY_API_KEY')}",
    }

    akhil_mcp_connection: StreamableHttpConnection = {
        "transport": "streamable_http",
        "url": "http://localhost:3510/mcp",
    }

    connections: dict[str, Connection] = {
        "tavily_mcp_server": tavily_connection,
        "akhil_mcp_server": akhil_mcp_connection,
    }

    client = MultiServerMCPClient(connections)

    # Gets tools from BOTH servers
    tools = await client.get_tools()

    print("Available tools:")
    for tool in tools:
        print(f"- {tool.name}")

    tools_by_name = {tool.name: tool for tool in tools}

    # Tavily MCP tool
    search_result = await tools_by_name["tavily_search"].ainvoke(
        {"query": "What is the Groww app used for?"}
    )

    print("Search result:", search_result)

    # Your local MCP tool
    add_result = await tools_by_name["add_numbers"].ainvoke(
        {
            "first_number": 10,
            "second_number": 20,
        }
    )

    print("Addition result:", add_result)


if __name__ == "__main__":
    asyncio.run(main())
