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
    akhil_connection: StreamableHttpConnection = {
        "transport": "streamable_http",
        "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={os.getenv('TAVILY_API_KEY')}",
    }

    connections: dict[str, Connection] = {
        "tavily_mcp_server": akhil_connection,
    }

    client = MultiServerMCPClient(connections)

    # Get MCP tools as LangChain tools
    tools = await client.get_tools()

    # Convert the tool list into a dictionary
    tools_by_name = {tool.name: tool for tool in tools}

    search_result = await tools_by_name["tavily_search"].ainvoke(
        {
            "query": "What is the Groww app used for?"
        }
    )
    print("\nSearch result:")
    print(search_result)


if __name__ == "__main__":
    asyncio.run(main())
