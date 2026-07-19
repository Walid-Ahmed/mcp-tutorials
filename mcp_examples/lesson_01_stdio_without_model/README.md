# 01 — First MCP Tool: No Model

Start here. This example teaches the MCP protocol without OpenAI, an API key, an
agent framework, or an external web API.

## What you learn

- `server.py` publishes an ordinary Python function with `@mcp.tool()`.
- `client.py` starts the server over stdio.
- The client initializes an MCP session, discovers tools, and calls one directly.

## Run

From the repository root:

```bash
python -m mcp_examples.lesson_01_stdio_without_model.client
```

Expected output:

```text
DISCOVERED TOOLS: ['add']
TOOL RESULT: 5
```

You run only the client. With stdio transport, the client starts `server.py` as a
child process and stops it automatically.

## Flow

```text
client.py → starts server.py → lists tools → calls add(2, 3) → receives 5
```

There is no model in this flow. The code chooses `add` directly. Continue to
[`../lesson_02_http_two_terminals/`](../lesson_02_http_two_terminals/) to run the server and
client as separate commands.
