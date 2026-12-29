from __future__ import annotations

from blog_agent.models import EvidencePack, Mode

ROUTER_SYSTEM_PROMPT = (
    "You decide whether a technical blog post needs web research before it is planned.\n\n"
    "- Set needs_research=true for topics that depend on current events, recent releases, "
    "prices, benchmarks, or claims that should be cited.\n"
    "- Set needs_research=false for stable, textbook concepts (e.g., how a data structure works).\n"
    "- mode: 'closed_book' when no sources are needed; 'hybrid' when sources only support "
    "specific facts; 'open_book' when the post's claims should rest on sources.\n"
    "- When needs_research=true, give 2-4 specific, search-engine-ready queries.\n"
    "- When needs_research=false, return an empty queries list and mode 'closed_book'.\n"
    "Output must strictly match the RouterDecision schema."
)

MODE_GUIDANCE: dict[Mode, str] = {
    "closed_book": "Use general knowledge only. Do not state specific figures, dates, or recent events.",
    "hybrid": "Use general knowledge for concepts. Use the sources only for specific facts.",
    "open_book": "Ground every factual claim in the sources and cite them as [n].",
}


def format_research_context(mode: Mode, evidence: EvidencePack) -> str:
    return (
        f"Mode: {mode}\n"
        f"Mode guidance: {MODE_GUIDANCE[mode]}\n"
        f"Sources:\n{evidence.as_prompt_text()}"
    )
