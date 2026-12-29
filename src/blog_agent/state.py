from __future__ import annotations

import operator
from typing import Annotated, TypedDict

from blog_agent.models import EvidencePack, Mode, Plan, RouterDecision, Task


class SectionResult(TypedDict):
    task_id: int
    markdown: str


class WorkerInput(TypedDict):
    task: Task
    topic: str
    plan: Plan
    mode: Mode
    evidence: EvidencePack


class State(TypedDict):
    topic: str
    router_decision: RouterDecision
    evidence: EvidencePack
    plan: Plan
    # Workers finish in any order; the reducer sorts by task_id.
    sections: Annotated[list[SectionResult], operator.add]
    final: str
