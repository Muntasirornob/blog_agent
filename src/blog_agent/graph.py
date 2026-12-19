from __future__ import annotations

from langchain_core.language_models import BaseChatModel
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from blog_agent.nodes.orchestrator import make_orchestrator
from blog_agent.nodes.reducer import reducer
from blog_agent.nodes.worker import make_worker
from blog_agent.state import State


def fanout(state: State) -> list[Send]:
    return [
        Send("worker", {"task": task, "topic": state["topic"], "plan": state["plan"]})
        for task in state["plan"].tasks
    ]


def build_graph(llm: BaseChatModel):
    graph = StateGraph(State)
    graph.add_node("orchestrator", make_orchestrator(llm))
    graph.add_node("worker", make_worker(llm))
    graph.add_node("reducer", reducer)

    graph.add_edge(START, "orchestrator")
    graph.add_conditional_edges("orchestrator", fanout, ["worker"])
    graph.add_edge("worker", "reducer")
    graph.add_edge("reducer", END)
    return graph.compile()
