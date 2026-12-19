from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

from blog_agent.config import DEFAULT_MODEL, DEFAULT_OUTPUT_DIR
from blog_agent.graph import build_graph
from blog_agent.llm import build_llm
from blog_agent.output import save_markdown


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
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    args = parse_args(argv)

    graph = build_graph(build_llm(args.model))
    result = graph.invoke({"topic": args.topic, "sections": []})

    print(result["final"])
    path = save_markdown(result["final"], result["plan"].blog_title, args.out_dir)
    print(f"Saved to {path}", file=sys.stderr)
    return 0
