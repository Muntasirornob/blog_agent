from __future__ import annotations

from collections.abc import Callable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

from blog_agent.models import EvidencePack, RouterDecision
from blog_agent.prompts.research import ROUTER_SYSTEM_PROMPT
from blog_agent.state import State


def make_router(llm: BaseChatModel, research_enabled: bool) -> Callable[[State], dict]:
    decide = llm.with_structured_output(RouterDecision)

    def router(state: State) -> dict:
        if research_enabled:
            decision = decide.invoke(
                [
                    SystemMessage(content=ROUTER_SYSTEM_PROMPT),
                    HumanMessage(content=f"Topic: {state['topic']}"),
                ]
            )
        else:
            decision = RouterDecision(needs_research=False, mode="closed_book")
        return {"router_decision": decision, "evidence": EvidencePack()}

    return router
