"""Connect to an already-running MCP server over Streamable HTTP."""

import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


async def main() -> None:
    # This client does not start the server; Terminal 1 must already be running it.
    async with streamable_http_client("http://localhost:8000/mcp") as streams:
        read_stream, write_stream, _ = streams
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("DISCOVERED TOOLS:", [tool.name for tool in tools.tools])

            result = await session.call_tool("multiply", {"a": 4, "b": 5})
            print("TOOL RESULT:", result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
