import pytest
from pydantic import ValidationError

from blog_agent.models import Plan, Task


def make_task(task_id: int, section_type: str = "core") -> Task:
    return Task(
        id=task_id,
        title=f"Section {task_id}",
        goal="Understand the concept.",
        bullets=["Build a minimal example", "Measure latency", "List edge cases"],
        target_words=200,
        section_type=section_type,
    )


def make_plan(section_types: list[str]) -> dict:
    return {
        "blog_title": "Test",
        "audience": "Developers",
        "tone": "Practical",
        "blog_kind": "explainer",
        "tasks": [make_task(i, t) for i, t in enumerate(section_types, start=1)],
    }


VALID_TYPES = ["intro", "core", "examples", "common_mistakes", "conclusion"]


def test_valid_plan_is_accepted():
    assert len(Plan(**make_plan(VALID_TYPES)).tasks) == 5


def test_plan_rejects_missing_common_mistakes():
    with pytest.raises(ValidationError, match="exactly one 'common_mistakes'"):
        Plan(**make_plan(["intro", "core", "examples", "checklist", "conclusion"]))


def test_plan_rejects_too_many_tasks():
    with pytest.raises(ValidationError, match="5–7 tasks"):
        Plan(**make_plan(VALID_TYPES + ["core", "core", "core"]))
