from pathlib import Path
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio

mcp_server_script = Path(__file__).parent / "mcp_server.py"

server_params = StdioServerParameters(
    command="python", args=[str(mcp_server_script)], env={}
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # # Fetch all tools from the MCP server
            # tools = await session.list_tools()
            # print("Available tools:", tools)

            # Call add_numbers
            add_result = await session.call_tool(
                "add_numbers",
                arguments={
                    "first_number": 10,
                    "second_number": 20,
                },
            )

            print("Addition result:", add_result.content[0])

            # Call fetch_date
            date_result = await session.call_tool(
                "fetch_date",
                arguments={},
            )

            print("Date result:", date_result.content[0])


if __name__ == "__main__":
    asyncio.run(main())
