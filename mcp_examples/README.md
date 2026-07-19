# MCP Examples — Learn Gradually

These examples teach Model Context Protocol (MCP) one layer at a time. Start with
a server and direct client before adding a model, an agent framework, external
APIs, hosted servers, authentication, or real-world actions.

## Setup

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Lessons 1 and 2 do **not** use a model or API key. Lesson 3 and later OpenAI agent
examples require this value in `.env`:

```text
OPENAI_API_KEY=your_real_key_here
```

## Recommended learning order

| Step | Example | Main lesson | Model required? |
|---:|---|---|:---:|
| 1 | [`lesson_01_stdio_without_model/`](lesson_01_stdio_without_model/) | Publish, discover, and directly call one MCP tool | No |
| 2 | [`lesson_02_http_two_terminals/`](lesson_02_http_two_terminals/) | Run server and client separately with Streamable HTTP | No |
| 3 | [`lesson_03_agent_tool_selection/`](lesson_03_agent_tool_selection/) | Let a model choose an MCP tool | Yes |
| 4 | [`local_weather/`](local_weather/) | Call a live external API from an MCP tool | Yes |
| 5 | [`external_deepwiki_agent.py`](external_deepwiki_agent.py) | Use a hosted third-party MCP server | Yes |
| 6 | [`GMAIL_README.md`](GMAIL_README.md) | Add OAuth, private data, drafts, and send approval | Yes |
| 7 | [`X_README.md`](X_README.md) | Require human approval before a public action | Yes |

The progression is:

```text
MCP server
  → direct MCP client
  → separate HTTP server
  → model-driven tool selection
  → external API inside a tool
  → hosted MCP
  → authenticated and human-approved actions
```

## Lesson 1: stdio, no model

Run one command:

```bash
python -m mcp_examples.lesson_01_stdio_without_model.client
```

The client starts the server automatically, lists `add`, and calls it directly.
This isolates the core MCP ideas: server, transport, session, discovery, and tool
execution.

## Lesson 2: two terminals, no model

Terminal 1:

```bash
python -m mcp_examples.lesson_02_http_two_terminals.server
```

Terminal 2:

```bash
python -m mcp_examples.lesson_02_http_two_terminals.client
```

This uses Streamable HTTP, so the server runs independently until you stop it.

## Lesson 3: model chooses the tool

```bash
python -m mcp_examples.lesson_03_agent_tool_selection.agent
```

The OpenAI Agents SDK gives the discovered temperature-conversion tool to the
model and manages the tool loop. [`mcp_agent_utils.py`](mcp_agent_utils.py) holds
reusable local stdio connection and runner code.

## Lesson 4: local weather and an external API

```bash
python -m mcp_examples.local_weather.weather_agent "Toronto"
```

The server publishes `get_current_weather` through MCP. Inside that tool, ordinary
HTTP requests call Open-Meteo. MCP provides the tool connection; Open-Meteo
provides the live data. See the [dedicated weather README](local_weather/README.md).

## Lesson 5: hosted third-party MCP

```bash
python mcp_examples/external_deepwiki_agent.py
```

OpenAI connects to DeepWiki's hosted MCP server and allow-lists its read-only
`ask_question` tool. Send only public information to third-party MCP servers.

## Lessons 6 and 7: real actions

- [`GMAIL_README.md`](GMAIL_README.md) covers OAuth, private mailbox data, drafts,
  and a required `SEND` confirmation.
- [`X_README.md`](X_README.md) previews a post and requires a literal `POST`
  confirmation before publishing.

These are advanced examples because they access real accounts or cause external
side effects. Keep approval checks in Python rather than relying only on prompts.

## Example map

```text
mcp_examples/
├── lesson_01_stdio_without_model/
│   ├── server.py
│   └── client.py
├── lesson_02_http_two_terminals/
│   ├── server.py
│   └── client.py
├── lesson_03_agent_tool_selection/
│   ├── server.py
│   └── agent.py
├── local_weather/
│   ├── weather_server.py
│   └── weather_agent.py
├── mcp_agent_utils.py
├── external_deepwiki_agent.py
├── gmail_server.py / gmail_agent.py
└── x_server.py / x_agent.py
```

## Transport comparison

| Transport | Who starts the server? | Typical use |
|---|---|---|
| stdio | Client starts a local subprocess | Local tools and learning examples |
| Streamable HTTP | You run the server independently | Shared or separately deployed services |
| Hosted MCP tool | OpenAI connects to a remote server | Responses API-managed hosted integrations |

SSE is a legacy MCP transport. Prefer stdio or Streamable HTTP for new examples.

## Important stdio rule

Do not print debugging text to stdout from a stdio MCP server. stdout carries MCP
protocol messages, so ordinary text can corrupt the connection. Use stderr or a
log file for server diagnostics. Client and agent processes may print normally.

## Official references

- [OpenAI Agents SDK: MCP](https://openai.github.io/openai-agents-python/mcp/)
- [MCP Python SDK: writing clients](https://py.sdk.modelcontextprotocol.io/client/)
- [MCP Python SDK: building servers](https://py.sdk.modelcontextprotocol.io/server/)
