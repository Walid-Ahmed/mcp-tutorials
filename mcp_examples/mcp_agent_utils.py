"""Reusable helpers for agents that connect to local MCP servers."""

import sys
from pathlib import Path

from agents import Agent, Runner
from agents.mcp import MCPServerStdio, create_static_tool_filter


async def run_local_mcp_agent(
    *,
    server_script: Path,
    server_name: str,
    allowed_tools: list[str],
    agent_name: str,
    instructions: str,
    prompt: str,
    model: str = "gpt-5-nano",
) -> str:
    """Run one agent using an allow-listed set of tools from a local MCP server."""
    # `async with` starts the server subprocess and always closes it afterward.
    async with MCPServerStdio(
        name=server_name,
        params={
            # Use the same Python interpreter that is running the agent.
            "command": sys.executable,
            "args": [str(server_script)],
        },
        # Only expose the tools that this particular agent is allowed to call.
        tool_filter=create_static_tool_filter(allowed_tool_names=allowed_tools),
        cache_tools_list=True,
    ) as mcp_server:
        # Listing the tools proves they came from MCP rather than this agent file.
        discovered_tools = await mcp_server.list_tools()
        print("MCP TOOLS:", [tool.name for tool in discovered_tools])

        agent = Agent(
            name=agent_name,
            instructions=instructions,
            model=model,
            mcp_servers=[mcp_server],
        )

        # Runner manages model calls, MCP tool calls, and tool observations.
        result = await Runner.run(agent, prompt)
        return result.final_output
