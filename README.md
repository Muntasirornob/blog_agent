# Blog Agent

A LangGraph pipeline that turns a topic into a technical blog post:

1. **Orchestrator** plans the post (title, audience, tone, and 5–7 sections).
2. **Workers** write each section in parallel.
3. **Reducer** assembles the sections in order into Markdown.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
copy .env.example .env   # then set OPENAI_API_KEY
```

## Usage

```powershell
blog-agent "Write a blog on Self Attention"
blog-agent "Write a blog on Self Attention" --model gpt-4.1-mini --out-dir outputs
# or
python -m blog_agent "Write a blog on Self Attention"
```

The post is printed to stdout and saved as Markdown in the output directory (default `outputs/`).

## Tests

```powershell
pytest
```

Tests use a fake LLM, so they make no API calls.

## Project layout

```text
src/blog_agent/
├── cli.py            # command-line entry point
├── config.py         # defaults (model, output directory)
├── llm.py            # chat model factory
├── models.py         # Task and Plan schemas
├── state.py          # LangGraph state types
├── graph.py          # build_graph(llm): wires nodes and fan-out
├── output.py         # filename slug and file writing
├── prompts/          # system prompts for planner and writer
├── nodes/            # orchestrator, worker, reducer
└── tools/            # placeholder for MCP clients and research tools
tests/
```
