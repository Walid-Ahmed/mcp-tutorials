"""MCP server that stays running and accepts Streamable HTTP connections."""

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("HTTP Math Server")


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


if __name__ == "__main__":
    # Unlike stdio, this server stays running independently of any one client.
    # FastMCP's default Streamable HTTP endpoint is http://localhost:8000/mcp.
    mcp.run(transport="streamable-http")
