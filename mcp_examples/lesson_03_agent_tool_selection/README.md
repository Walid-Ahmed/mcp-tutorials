# 03 — Let a Model Choose the MCP Tool

Lessons 01 and 02 called tools directly from Python. This lesson adds an OpenAI
agent so the model can discover and choose the tool.

## Run

Add `OPENAI_API_KEY` to the repository's `.env`, then run:

```bash
python -m mcp_examples.lesson_03_agent_tool_selection.agent
```

Expected output has this shape:

```text
MCP TOOLS: ['celsius_to_fahrenheit']
FINAL ANSWER: 25 degrees Celsius is 77 degrees Fahrenheit.
```

## Flow

```text
User prompt
    ↓
Model sees the MCP tool schema and chooses celsius_to_fahrenheit
    ↓
Local MCP server executes the Python function
    ↓
Agents SDK returns the result to the model
    ↓
Model writes the final answer
```

The shared [`../mcp_agent_utils.py`](../mcp_agent_utils.py) contains reusable
stdio startup, discovery, agent creation, execution, and cleanup code. This keeps
`agent.py` focused on the settings unique to this lesson.

Continue to [`../local_weather/`](../local_weather/) to replace the small local
calculation with a tool that calls a live external API.
