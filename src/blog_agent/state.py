from __future__ import annotations

import operator
from typing import Annotated, TypedDict

from blog_agent.models import Plan, Task


class SectionResult(TypedDict):
    task_id: int
    markdown: str


class WorkerInput(TypedDict):
    task: Task
    topic: str
    plan: Plan


class State(TypedDict):
    topic: str
    plan: Plan
    # Workers finish in any order; the reducer sorts by task_id.
    sections: Annotated[list[SectionResult], operator.add]
    final: str
