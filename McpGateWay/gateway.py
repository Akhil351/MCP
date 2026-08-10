import os
from datetime import date

from dotenv import load_dotenv
from fastmcp import FastMCP
from fastmcp.server import create_proxy


load_dotenv()


# --------------------------------
# Create main MCP server
# --------------------------------
mcp = FastMCP("Akhil MCP Server")


# --------------------------------
# Local Tools
# --------------------------------
@mcp.tool()
def add_numbers(first_number: int, second_number: int) -> dict:
    """Add two numbers and return the result."""

    result = first_number + second_number

    return {
        "first_number": first_number,
        "second_number": second_number,
        "result": result,
    }


@mcp.tool()
def fetch_date() -> dict:
    """Return today's date."""

    return {
        "date": date.today().strftime("%m-%d-%Y"),
        "message": "Hello, MCP!",
    }


# --------------------------------
# Tavily Remote MCP Server
# --------------------------------
tavily_api_key = os.getenv("TAVILY_API_KEY")

if not tavily_api_key:
    raise RuntimeError("TAVILY_API_KEY is missing from .env")

tavily_url = (
    "https://mcp.tavily.com/mcp/"
    f"?tavilyApiKey={tavily_api_key}"
)

# Create proxy for Tavily MCP
tavily_mcp = create_proxy(
    tavily_url,
    name="Tavily MCP",
)

# Add Tavily tools to our main MCP server
mcp.mount(tavily_mcp)


# --------------------------------
# Start Main MCP Server
# --------------------------------
if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="localhost",
        port=3510,
    )
    
    
# create_proxy() = connect to another MCP server
# mount()        = add that server's tools to my server