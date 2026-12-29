from __future__ import annotations

from collections.abc import Callable

from blog_agent.models import EvidenceItem, EvidencePack
from blog_agent.state import State

SearchFn = Callable[[str], list[EvidenceItem]]


def make_research(search: SearchFn | None) -> Callable[[State], dict]:
    def research(state: State) -> dict:
        # Routing only reaches this node when research is enabled; the guard keeps the node safe otherwise.
        if search is None:
            return {"evidence": EvidencePack()}

        seen_urls: set[str] = set()
        items: list[EvidenceItem] = []
        for query in state["router_decision"].queries:
            for item in search(query):
                if item.url not in seen_urls:
                    seen_urls.add(item.url)
                    items.append(item)
        return {"evidence": EvidencePack(items=items)}

    return research
