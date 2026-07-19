# What this file does: connects an OpenAI agent to the local weather MCP server.
"""OpenAI agent that discovers and uses a local weather MCP server.

Run from the repository root:
    python -m mcp_examples.local_weather.weather_agent
    python -m mcp_examples.local_weather.weather_agent "Mexico City"

Flow:
1. The weather agent passes its settings to the shared MCP helper.
2. The helper launches weather_server.py and discovers get_current_weather.
3. The model chooses the MCP tool.
4. The server calls Open-Meteo and returns live weather.
5. The helper completes the tool loop and returns the final answer.

Unlike openai/live_weather_api_agent.py, this file does not define the tool
schema or call the weather function directly. The MCP server owns and publishes
that capability.
"""

import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from mcp_examples.mcp_agent_utils import run_local_mcp_agent


# MCP startup, server communication, and model calls spend time waiting for I/O.
# `async def` allows this function to use `await` for those operations.
async def main() -> None:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("Add OPENAI_API_KEY to a .env file")

    city = sys.argv[1] if len(sys.argv) > 1 else "Toronto"
    server_script = Path(__file__).with_name("weather_server.py")

    # The shared helper handles MCP startup, tool discovery, Agent creation,
    # Runner execution, and server cleanup for any local stdio MCP example.
    final_answer = await run_local_mcp_agent(
        server_script=server_script,
        server_name="Local Weather Server",
        allowed_tools=["get_current_weather"],
        agent_name="Weather Agent",
        instructions=(
            "Use the MCP weather tool for current conditions. "
            "Give a short answer and mention the resolved location."
        ),
        prompt=f"What is the current weather in {city}?",
    )
    print("FINAL ANSWER:", final_answer)


if __name__ == "__main__":
    # An async function does not run when called like a normal function.
    # asyncio.run() creates the event loop, runs main(), and closes the loop.
    asyncio.run(main())
