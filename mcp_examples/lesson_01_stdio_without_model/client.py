"""Discover and call an MCP tool directly, without an LLM or API key."""

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    server_script = Path(__file__).with_name("server.py")
    server = StdioServerParameters(
        # Start the server with the same Python interpreter as this client.
        command=sys.executable,
        args=[str(server_script)],
    )

    # stdio_client starts server.py and opens communication streams to it.
    async with stdio_client(server) as (read_stream, write_stream):
        # ClientSession speaks the MCP protocol over those streams.
        async with ClientSession(read_stream, write_stream) as session:
            # Every MCP connection begins with an initialization handshake.
            await session.initialize()

            tools = await session.list_tools()
            print("DISCOVERED TOOLS:", [tool.name for tool in tools.tools])

            # This is a direct MCP call. No model chooses the tool in this lesson.
            result = await session.call_tool("add", {"a": 2, "b": 3})
            print("TOOL RESULT:", result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
