from __future__ import annotations

from collections.abc import Callable

from tavily import TavilyClient

from blog_agent.config import DEFAULT_MAX_RESULTS
from blog_agent.models import EvidenceItem

SNIPPET_MAX_CHARS = 300


def make_tavily_search(
    api_key: str, max_results: int = DEFAULT_MAX_RESULTS
) -> Callable[[str], list[EvidenceItem]]:
    client = TavilyClient(api_key=api_key)

    def search(query: str) -> list[EvidenceItem]:
        response = client.search(query, max_results=max_results)
        return [
            EvidenceItem(
                title=result.get("title") or result["url"],
                url=result["url"],
                published_at=result.get("published_date"),
                snippet=(result.get("content") or "")[:SNIPPET_MAX_CHARS] or None,
            )
            for result in response.get("results", [])
            if result.get("url")
        ]

    return search
