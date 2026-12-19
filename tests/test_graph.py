from langchain_core.messages import AIMessage

from blog_agent.graph import build_graph
from blog_agent.models import Plan


class FakeStructuredLLM:
    def __init__(self, plan: Plan):
        self._plan = plan

    def invoke(self, _messages):
        return self._plan


class FakeLLM:
    """Returns a canned plan for structured output and echoes the section title."""

    def __init__(self, plan: Plan):
        self._plan = plan

    def with_structured_output(self, _schema):
        return FakeStructuredLLM(self._plan)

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
        tasks=list(reversed(tasks)),
    )


def test_graph_assembles_sections_in_task_order():
    graph = build_graph(FakeLLM(make_plan()))

    result = graph.invoke({"topic": "Self Attention", "sections": []})

    assert result["final"].startswith("# Self Attention Explained\n\n")
    positions = [result["final"].index(f"## Part {i}") for i in range(1, 6)]
    assert positions == sorted(positions)
