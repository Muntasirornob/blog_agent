from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator

SectionType = Literal[
    "intro", "core", "examples", "checklist", "common_mistakes", "conclusion"
]


class Task(BaseModel):
    id: int
    title: str
    goal: str = Field(
        ...,
        description="One sentence describing what the reader should be able to do/understand after this section.",
    )
    bullets: list[str] = Field(
        ...,
        min_length=3,
        max_length=5,
        description="3–5 concrete, non-overlapping subpoints to cover in this section.",
    )
    target_words: int = Field(
        ...,
        description="Target word count for this section (120–450).",
    )
    section_type: SectionType = Field(
        ...,
        description="Use 'common_mistakes' exactly once in the plan.",
    )


class Plan(BaseModel):
    blog_title: str
    audience: str = Field(..., description="Who this blog is for.")
    tone: str = Field(..., description="Writing tone (e.g., practical, crisp).")
    tasks: list[Task]

    @model_validator(mode="after")
    def check_structure(self) -> Plan:
        if not 5 <= len(self.tasks) <= 7:
            raise ValueError(f"Plan must have 5–7 tasks, got {len(self.tasks)}.")
        mistakes = sum(t.section_type == "common_mistakes" for t in self.tasks)
        if mistakes != 1:
            raise ValueError(
                f"Plan must have exactly one 'common_mistakes' section, got {mistakes}."
            )
        return self
