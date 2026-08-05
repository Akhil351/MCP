from fastmcp import FastMCP
from datetime import date

# Create the instance of FastMCP
mcp = FastMCP()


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


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="localhost", port=3510)
    


# npx @modelcontextprotocol/inspector
