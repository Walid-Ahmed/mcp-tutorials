# MCP Tutorials

A gradual, hands-on introduction to Model Context Protocol (MCP) with Python.
The lessons begin with one tool and a direct client—no model or API key—before
adding HTTP transport, model-driven tool selection, external APIs, hosted MCP,
OAuth, and human-approved actions.

## Start here

Read the complete [MCP learning guide](mcp_examples/README.md). Follow the lessons
in order:

1. [`lesson_01_stdio_without_model`](mcp_examples/lesson_01_stdio_without_model/)
   — publish, discover, and call an MCP tool directly.
2. [`lesson_02_http_two_terminals`](mcp_examples/lesson_02_http_two_terminals/)
   — run server and client separately with Streamable HTTP.
3. [`lesson_03_agent_tool_selection`](mcp_examples/lesson_03_agent_tool_selection/)
   — let an OpenAI model choose a simple MCP tool.
4. [`local_weather`](mcp_examples/local_weather/) — call a live external API from
   an MCP tool.
5. [`external_deepwiki_agent.py`](mcp_examples/external_deepwiki_agent.py) — use a
   hosted third-party MCP server.
6. [`GMAIL_README.md`](mcp_examples/GMAIL_README.md) — add OAuth, private data,
   drafts, and send approval.
7. [`X_README.md`](mcp_examples/X_README.md) — require approval before a public
   action.

## Setup

```bash
git clone https://github.com/Walid-Ahmed/mcp-tutorials.git
cd mcp-tutorials
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Lessons 1 and 2 require no API key. Lesson 3 and later model-driven examples use
`OPENAI_API_KEY` from `.env`.

## First command

```bash
python -m mcp_examples.lesson_01_stdio_without_model.client
```

Expected output:

```text
DISCOVERED TOOLS: ['add']
TOOL RESULT: 5
```

## Direct function calling comparison

The [`openai/live_weather_api_agent.py`](openai/live_weather_api_agent.py) example
calls the same weather function without MCP. The
[`direct_tools_vs_mcp.md`](docs/direct_tools_vs_mcp.md) guide explains what MCP
changes and what remains ordinary function calling or HTTP API usage.

## Repository structure

```text
mcp-tutorials/
├── README.md
├── requirements.txt
├── mcp_examples/
│   ├── README.md
│   ├── lesson_01_stdio_without_model/
│   ├── lesson_02_http_two_terminals/
│   ├── lesson_03_agent_tool_selection/
│   ├── local_weather/
│   ├── external_deepwiki_agent.py
│   ├── gmail_agent.py / gmail_server.py
│   └── x_agent.py / x_server.py
├── openai/
│   └── live_weather_api_agent.py
└── docs/
    └── direct_tools_vs_mcp.md
```

## Safety

- Never commit `.env`, `credentials.json`, or `token.json`.
- Treat third-party MCP servers as external services; send only appropriate data.
- Keep approval checks in Python before email sends, posts, or other side effects.
- Do not print ordinary debugging text to stdout from a stdio MCP server.

## Official references

- [OpenAI Agents SDK: MCP](https://openai.github.io/openai-agents-python/mcp/)
- [MCP Python SDK: writing clients](https://py.sdk.modelcontextprotocol.io/client/)
- [MCP Python SDK: building servers](https://py.sdk.modelcontextprotocol.io/server/)
