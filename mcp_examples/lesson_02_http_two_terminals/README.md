# 02 — MCP with Two Terminals

This example separates the MCP server and client using Streamable HTTP. It still
uses no model and requires no API key.

## Terminal 1: start the server

From the repository root:

```bash
python -m mcp_examples.lesson_02_http_two_terminals.server
```

Leave it running. The MCP endpoint is `http://localhost:8000/mcp`.

## Terminal 2: run the client

```bash
python -m mcp_examples.lesson_02_http_two_terminals.client
```

Expected client output:

```text
DISCOVERED TOOLS: ['multiply']
TOOL RESULT: 20
```

Stop the server in Terminal 1 with `Ctrl+C`.

## What changed from lesson 01?

| Lesson 01: stdio | Lesson 02: Streamable HTTP |
|---|---|
| Client starts the server | You start the server separately |
| One command | Two commands in two terminals |
| Communication uses stdin/stdout | Communication uses an HTTP endpoint |
| Best for local child processes | Useful for independently running servers |

Continue to [`../lesson_03_agent_tool_selection/`](../lesson_03_agent_tool_selection/) to let a
model decide when to call an MCP tool.
