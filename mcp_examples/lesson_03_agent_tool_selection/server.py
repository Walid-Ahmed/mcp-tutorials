"""Simple MCP server used by the first model-driven agent lesson."""

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Temperature Conversion Server")


@mcp.tool()
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a Celsius temperature to Fahrenheit."""
    return (celsius * 9 / 5) + 32


if __name__ == "__main__":
    mcp.run(transport="stdio")
