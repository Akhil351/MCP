# Model Context Protocol (MCP) Learning Project 2026

A comprehensive learning project demonstrating Model Context Protocol (MCP) concepts with practical examples, from creating basic MCP servers and clients to HTTP transport, third-party MCP servers, LangChain integration, and MCP Gateway implementation.

## Overview

This repository contains progressive examples for learning how **MCP clients and servers communicate**, how tools are exposed through MCP, and how multiple MCP servers can be integrated into AI applications.

The project starts with a simple local MCP server using `stdio`, then moves to Streamable HTTP, LangChain MCP adapters, third-party MCP servers such as Tavily, and finally an MCP Gateway that combines tools from multiple MCP servers into a single endpoint.

## Features

- **Basic MCP Server**: Creating MCP servers using FastMCP
- **MCP Tools**: Exposing Python functions as MCP tools
- **stdio Transport**: Local client-server communication
- **MCP Client**: Connecting to an MCP server using `ClientSession`
- **LangChain MCP Client**: Using `MultiServerMCPClient`
- **Streamable HTTP**: Running MCP servers over HTTP
- **MCP Inspector**: Testing and inspecting MCP tools
- **Third-Party MCP**: Connecting to Tavily MCP Server
- **Multiple MCP Servers**: Loading tools from multiple servers
- **MCP Proxy**: Connecting one MCP server to another
- **MCP Gateway**: Exposing local and remote MCP tools through one endpoint

## Prerequisites

- Python 3.12+
- Node.js
- `uv`
- Tavily API key
- MCP Inspector

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Akhil351/MCP.git
cd MCP
```

2. Install dependencies using `uv`:

```bash
uv sync
```

3. Activate the virtual environment:

```bash
source .venv/bin/activate
```

4. Set up environment variables:

```bash
cp .env.example .env
```

Add your Tavily API key:

```env
TAVILY_API_KEY=your_tavily_api_key
```

## Project Structure

```text
MCP/
├── CreateMcp/                  # Basic MCP server and client
│   ├── mcp_server.py           # FastMCP server using stdio
│   ├── client.py               # MCP Python SDK client
│   └── langchain_client.py     # LangChain MCP client
│
├── HttpMcp/                    # Streamable HTTP MCP examples
│   ├── http_mcp_server.py      # HTTP MCP server
│   └── langchain_client.py     # HTTP MCP client
│
├── ThirdPartyMCP/              # Third-party MCP integration
│   └── third_party_mcp_server.py
│
├── McpGateWay/                 # MCP Gateway implementation
│   ├── gateway.py              # Main gateway MCP server
│   └── langchain_client.py     # Client for gateway
│
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Examples

### 1. Basic MCP Server

Creates a simple MCP server using `FastMCP`.

The server exposes tools such as:

```text
add_numbers
fetch_date
```

Example:

```python
from fastmcp import FastMCP

mcp = FastMCP()


@mcp.tool()
def add_numbers(first_number: int, second_number: int) -> dict:
    """Add two numbers and return the result."""

    return {
        "first_number": first_number,
        "second_number": second_number,
        "result": first_number + second_number,
    }
```

The server runs using `stdio`:

```python
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

**Run:**

```bash
python CreateMcp/mcp_server.py
```

---

### 2. MCP Client using stdio

The MCP client connects to the local MCP server using:

```python
ClientSession
StdioServerParameters
stdio_client
```

The client starts the MCP server and communicates through standard input and output.

Architecture:

```text
MCP Client
    ↓
stdio
    ↓
MCP Server
    ↓
Tools
```

Example:

```python
server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(mcp_server_script)],
)
```

The client can then invoke tools:

```python
result = await session.call_tool(
    "add_numbers",
    arguments={
        "first_number": 10,
        "second_number": 20,
    },
)
```

**Run:**

```bash
python CreateMcp/client.py
```

---

### 3. LangChain MCP Client

Instead of manually managing the MCP session, LangChain MCP adapters can be used.

```python
from langchain_mcp_adapters.client import MultiServerMCPClient
```

Example:

```python
client = MultiServerMCPClient(
    {
        "akhil_server": {
            "command": sys.executable,
            "args": [str(mcp_server_script)],
            "transport": "stdio",
        }
    }
)
```

Get all tools:

```python
tools = await client.get_tools()
```

Invoke a tool:

```python
result = await tools_by_name["add_numbers"].ainvoke(
    {
        "first_number": 10,
        "second_number": 20,
    }
)
```

**Run:**

```bash
python CreateMcp/langchain_client.py
```

---

### 4. Streamable HTTP MCP Server

Instead of using `stdio`, the MCP server can run over HTTP.

```python
if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="localhost",
        port=3510,
    )
```

The MCP server will be available at:

```text
http://localhost:3510/mcp
```

Architecture:

```text
MCP Client
    ↓
Streamable HTTP
    ↓
http://localhost:3510/mcp
    ↓
FastMCP Server
```

**Run server:**

```bash
python HttpMcp/http_mcp_server.py
```

**Run client:**

```bash
python HttpMcp/langchain_client.py
```

---

### 5. MCP Inspector

MCP Inspector can be used to inspect and test MCP servers.

Start MCP Inspector:

```bash
npx @modelcontextprotocol/inspector
```

Connect using:

```text
Transport: Streamable HTTP
URL: http://localhost:3510/mcp
```

After connecting, available tools can be viewed and executed directly.

Example tools:

```text
add_numbers
fetch_date
```

---

### 6. Third-Party MCP Server - Tavily

This example demonstrates connecting to an existing remote MCP server.

Tavily MCP Server:

```text
https://mcp.tavily.com/mcp/
```

The API key is passed using environment variables:

```python
tavily_connection: StreamableHttpConnection = {
    "transport": "streamable_http",
    "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={os.getenv('TAVILY_API_KEY')}",
}
```

The Tavily MCP server exposes tools such as:

```text
tavily_search
tavily_extract
tavily_crawl
tavily_map
tavily_research
```

Example Tavily search:

```python
search_result = await tools_by_name["tavily_search"].ainvoke(
    {
        "query": "What is Model Context Protocol?"
    }
)
```

**Run:**

```bash
python ThirdPartyMCP/third_party_mcp_server.py
```

---

### 7. Multiple MCP Servers

`MultiServerMCPClient` can manage multiple MCP servers.

Example:

```python
connections = {
    "akhil_server": {
        "transport": "streamable_http",
        "url": "http://localhost:3510/mcp",
    },
    "another_server": {
        "transport": "streamable_http",
        "url": "https://example.com/mcp",
    },
}
```

Then:

```python
tools = await client.get_tools()
```

returns tools from all configured MCP servers.

Architecture:

```text
MultiServerMCPClient
        │
        ├── MCP Server 1
        │      ├── tool_1
        │      └── tool_2
        │
        └── MCP Server 2
               ├── tool_3
               └── tool_4
```

---

### 8. MCP Gateway

The MCP Gateway combines tools from local and remote MCP servers and exposes them through a single MCP endpoint.

Architecture:

```text
LangChain Client
       ↓
http://localhost:3510/mcp
       ↓
MCP Gateway
       │
       ├── Local Tools
       │      ├── add_numbers
       │      └── fetch_date
       │
       └── Tavily MCP Server
              ├── tavily_search
              ├── tavily_extract
              ├── tavily_crawl
              ├── tavily_map
              └── tavily_research
```

A proxy is created for Tavily:

```python
tavily_mcp = create_proxy(
    tavily_url,
    name="Tavily MCP",
)
```

The remote MCP server is then mounted:

```python
mcp.mount(tavily_mcp)
```

Simple meaning:

```text
create_proxy() = Connect to another MCP server
mount()        = Expose that server's tools through this MCP server
```

The client only needs to connect to:

```text
http://localhost:3510/mcp
```

but receives both local and Tavily tools.

**Run Gateway:**

```bash
python McpGateWay/gateway.py
```

**Run Gateway Client:**

```bash
python McpGateWay/langchain_client.py
```

Expected tools:

```text
add_numbers
fetch_date
tavily_search
tavily_extract
tavily_crawl
tavily_map
tavily_research
```

## Key Concepts

### MCP Host

The AI application that uses MCP clients to communicate with MCP servers.

```text
User
  ↓
MCP Host
  ↓
MCP Client
```

Examples can include AI applications, IDEs, or agent systems.

### MCP Client

The MCP client creates and manages communication with an MCP server.

```text
MCP Client → MCP Server
```

The client can:

- Initialize the MCP session
- Discover tools
- Call tools
- Receive results

### MCP Server

The MCP server exposes functionality to MCP clients.

```text
MCP Server
   ├── Tools
   ├── Resources
   └── Prompts
```

### MCP Tools

Tools are functions exposed by an MCP server.

Example:

```python
@mcp.tool()
def add_numbers(first_number: int, second_number: int):
    return first_number + second_number
```

### stdio Transport

Used mainly for communication between local MCP clients and servers.

```text
Client
  ↓ stdin/stdout
Local MCP Server
```

### Streamable HTTP

Allows MCP clients to communicate with MCP servers over HTTP.

```text
Client
  ↓ HTTP
Remote / Local MCP Server
```

Example endpoint:

```text
http://localhost:3510/mcp
```

### MultiServerMCPClient

A LangChain helper that allows an application to work with multiple MCP servers.

```text
MultiServerMCPClient
   ├── MCP Server 1
   ├── MCP Server 2
   └── MCP Server 3
```

### `get_tools()`

Loads MCP tools and converts them into LangChain-compatible tools.

```python
tools = await client.get_tools()
```

### `ainvoke()`

Executes a LangChain tool asynchronously.

```python
result = await tool.ainvoke(arguments)
```

### MCP Proxy

A proxy connects one MCP server to another MCP server.

```text
Your MCP Server
      ↓
MCP Proxy
      ↓
Remote MCP Server
```

### MCP Gateway

A gateway provides a single MCP endpoint that can expose tools from multiple MCP servers.

```text
MCP Client
    ↓
MCP Gateway
    ├── Local MCP Server
    ├── Tavily MCP Server
    └── Other MCP Servers
```

## Dependencies

- **fastmcp**: Creating MCP servers, tools, proxies, and HTTP endpoints
- **mcp**: Official MCP Python SDK
- **langchain-mcp-adapters**: Integrating MCP servers with LangChain
- **python-dotenv**: Loading environment variables
- **asyncio**: Asynchronous execution
- **uv**: Python package and environment management

## Configuration

The project uses environment variables for API key management.

Configure the `.env` file:

```env
TAVILY_API_KEY=your_tavily_api_key_here
```

Never commit real API keys to GitHub.

## Usage

Run the basic MCP client:

```bash
python CreateMcp/client.py
```

Run the LangChain MCP client:

```bash
python CreateMcp/langchain_client.py
```

Run the HTTP MCP server:

```bash
python HttpMcp/http_mcp_server.py
```

Run the third-party Tavily MCP example:

```bash
python ThirdPartyMCP/third_party_mcp_server.py
```

Run the MCP Gateway:

```bash
python McpGateWay/gateway.py
```

Run the Gateway client:

```bash
python McpGateWay/langchain_client.py
```

## Learning Path

Follow the examples in this order for the best learning experience:

1. Understand MCP Host, Client, Server, and Tools
2. Create a basic MCP server
3. Create an MCP client using `stdio`
4. Connect MCP with LangChain
5. Create a Streamable HTTP MCP server
6. Test MCP servers using MCP Inspector
7. Connect to third-party MCP servers
8. Work with multiple MCP servers
9. Create MCP proxies
10. Build an MCP Gateway

## Architecture Summary

```text
User
  ↓
AI Application / Agent
  ↓
MCP Client
  ↓
MCP Server / Gateway
  ├── Local Tools
  ├── Tavily MCP
  ├── APIs
  ├── Databases
  └── Other MCP Servers
```

## Contributing

This is a personal learning project. Feel free to fork the repository and experiment with your own MCP servers, clients, tools, and integrations.

## License

MIT License - feel free to use this project for your own learning and experimentation.

---

Built with Python, FastMCP, LangChain MCP Adapters, Tavily MCP, and Model Context Protocol for learning MCP client-server architecture and tool integration.
