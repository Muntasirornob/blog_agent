from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from blog_agent.config import DEFAULT_MODEL, DEFAULT_OUTPUT_DIR
from blog_agent.graph import build_graph
from blog_agent.llm import build_llm
from blog_agent.output import save_markdown
from blog_agent.tools.search import make_tavily_search


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="blog-agent",
        description="Generate a technical blog post on a topic.",
    )
    parser.add_argument("topic", help="Topic to write about, e.g. 'Self Attention'.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Chat model name.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory where the Markdown file is saved.",
    )
    parser.add_argument(
        "--no-research",
        action="store_true",
        help="Skip web research and write from general knowledge only.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    args = parse_args(argv)

    search = None
    if not args.no_research:
        api_key = os.environ.get("TAVILY_API_KEY")
        if not api_key:
            print(
                "TAVILY_API_KEY is not set. Add it to .env or use --no-research.",
                file=sys.stderr,
            )
            return 1
        search = make_tavily_search(api_key)

    graph = build_graph(build_llm(args.model), search=search)
    result = graph.invoke({"topic": args.topic, "sections": []})

    print(result["final"])
    path = save_markdown(result["final"], result["plan"].blog_title, args.out_dir)
    print(f"Saved to {path}", file=sys.stderr)
    return 0
    result = graph.invoke({"topic": args.topic, "sections": []})

    print(result["final"])
    path = save_markdown(result["final"], result["plan"].blog_title, args.out_dir)
    print(f"Saved to {path}", file=sys.stderr)
    return 0
