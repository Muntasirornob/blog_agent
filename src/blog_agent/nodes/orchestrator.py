from __future__ import annotations

from collections.abc import Callable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

from blog_agent.models import Plan
from blog_agent.prompts.planner import PLANNER_SYSTEM_PROMPT
from blog_agent.prompts.research import format_research_context
from blog_agent.state import State


def make_orchestrator(llm: BaseChatModel) -> Callable[[State], dict]:
    planner = llm.with_structured_output(Plan)

    def orchestrator(state: State) -> dict:
        plan = planner.invoke(
            [
                SystemMessage(content=PLANNER_SYSTEM_PROMPT),
                HumanMessage(
                    content=(
                        f"Topic: {state['topic']}\n"
                        + format_research_context(
                            state["router_decision"].mode, state["evidence"]
                        )
                    )
                ),
            ]
        )
        return {"plan": plan}

    return orchestrator
