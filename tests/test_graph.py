from langchain_core.messages import AIMessage

from blog_agent.graph import build_graph
from blog_agent.models import EvidenceItem, Plan, RouterDecision


class FakeStructuredLLM:
    def __init__(self, result):
        self._result = result

    def invoke(self, _messages):
        return self._result


class FakeLLM:
    """Returns canned structured output per schema and echoes the section title."""

    def __init__(self, plan: Plan, decision: RouterDecision | None = None):
        self._plan = plan
        self._decision = decision or RouterDecision(needs_research=False, mode="closed_book")

    def with_structured_output(self, schema):
        result = self._decision if schema is RouterDecision else self._plan
        return FakeStructuredLLM(result)

    def invoke(self, messages):
        human = messages[-1].content
        section_line = next(l for l in human.splitlines() if l.startswith("Section: "))
        return AIMessage(content=f"## {section_line.removeprefix('Section: ')}\n\nBody.\n")


def make_plan() -> Plan:
    types = ["intro", "core", "examples", "common_mistakes", "conclusion"]
    tasks = [
        {
            "id": i,
            "title": f"Part {i}",
            "goal": "Learn it.",
            "bullets": ["Do A", "Do B", "Do C"],
            "target_words": 150,
            "section_type": t,
        }
        for i, t in enumerate(types, start=1)
    ]
    # Reverse order so the test fails if the reducer does not sort by task id.
    return Plan(
        blog_title="Self Attention Explained",
        audience="Developers",
        tone="Practical",
        blog_kind="explainer",
        tasks=list(reversed(tasks)),
    )


def test_graph_assembles_sections_in_task_order():
    graph = build_graph(FakeLLM(make_plan()))

    result = graph.invoke({"topic": "Self Attention", "sections": []})

    assert result["final"].startswith("# Self Attention Explained\n\n")
    positions = [result["final"].index(f"## Part {i}") for i in range(1, 6)]
    assert positions == sorted(positions)


def test_research_dedupes_urls_and_feeds_evidence_to_plan():
    decision = RouterDecision(
        needs_research=True, mode="open_book", queries=["q1", "q2"]
    )
    searched: list[str] = []

    def fake_search(query: str) -> list[EvidenceItem]:
        searched.append(query)
        return [
            EvidenceItem(title="A", url="https://a.dev"),
            EvidenceItem(title="A again", url="https://a.dev"),
            EvidenceItem(title="B", url="https://b.dev"),
        ]

    graph = build_graph(FakeLLM(make_plan(), decision), search=fake_search)

    result = graph.invoke({"topic": "Self Attention", "sections": []})

    assert searched == ["q1", "q2"]
    assert result["router_decision"].mode == "open_book"
    assert [item.url for item in result["evidence"].items] == [
        "https://a.dev",
        "https://b.dev",
    ]
