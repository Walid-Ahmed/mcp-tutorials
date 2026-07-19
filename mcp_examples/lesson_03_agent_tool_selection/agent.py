"""Let an OpenAI agent discover and choose a simple MCP tool."""

import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from mcp_examples.mcp_agent_utils import run_local_mcp_agent


async def main() -> None:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("Add OPENAI_API_KEY to a .env file")

    final_answer = await run_local_mcp_agent(
        server_script=Path(__file__).with_name("server.py"),
        server_name="Temperature Conversion Server",
        allowed_tools=["celsius_to_fahrenheit"],
        agent_name="Temperature Agent",
        instructions="Use the MCP tool for temperature conversions.",
        prompt="Convert 25 degrees Celsius to Fahrenheit.",
    )
    print("FINAL ANSWER:", final_answer)


if __name__ == "__main__":
    asyncio.run(main())
