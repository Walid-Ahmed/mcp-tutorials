"""Smallest MCP server in this repository: one local addition tool."""

from mcp.server.fastmcp import FastMCP


# The server name helps clients identify this MCP connection.
mcp = FastMCP("First MCP Server")


# The decorator publishes this ordinary Python function as an MCP tool.
# FastMCP builds its input schema from the type hints and docstring.
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


if __name__ == "__main__":
    # The client starts this file as a subprocess and communicates over stdio.
    # Do not print debugging text here because stdout carries MCP messages.
    mcp.run(transport="stdio")
