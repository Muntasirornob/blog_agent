# Blog Agent

A LangGraph pipeline that turns a topic into a technical blog post:

1. **Router** decides whether the topic needs web research, and which mode to write in (`closed_book`, `hybrid`, `open_book`).
2. **Research** (optional) runs Tavily searches and collects de-duplicated sources.
3. **Orchestrator** plans the post (title, audience, tone, kind, and 5–7 sections).
4. **Workers** write each section in parallel.
5. **Reducer** assembles the sections in order into Markdown.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
copy .env.example .env   # then set OPENAI_API_KEY and TAVILY_API_KEY
```

## Usage

```powershell
blog-agent "Write a blog on Self Attention"
blog-agent "Write a blog on Self Attention" --model gpt-4.1-mini --out-dir outputs
blog-agent "Write a blog on Self Attention" --no-research   # skip Tavily, no TAVILY_API_KEY needed
# or
python -m blog_agent "Write a blog on Self Attention"
```

The post is printed to stdout and saved as Markdown in the output directory (default `outputs/`).

`.env` (your API keys) and `outputs/` are listed in `.gitignore`, so they are never committed.

## Tests

```powershell
pytest
```

Tests use a fake LLM, so they make no API calls.

## Project layout

```text
src/blog_agent/
├── cli.py            # command-line entry point
├── config.py         # defaults (model, output directory, Tavily max results)
├── llm.py            # chat model factory
├── models.py         # Task, Plan, RouterDecision, EvidenceItem, EvidencePack
├── state.py          # LangGraph state types
├── graph.py          # build_graph(llm, search): wires nodes and fan-out
├── output.py         # filename slug and file writing
├── prompts/          # router, planner, writer prompts and research mode guidance
├── nodes/            # router, research, orchestrator, worker, reducer
└── tools/            # Tavily search wrapper (MCP clients go here later)
tests/
```
