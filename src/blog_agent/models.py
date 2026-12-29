from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator

SectionType = Literal[
    "intro", "core", "examples", "checklist", "common_mistakes", "conclusion"
]
Mode = Literal["closed_book", "hybrid", "open_book"]
BlogKind = Literal["explainer", "tutorial", "news_roundup", "comparison", "system_design"]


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
    requires_research: bool = Field(
        False, description="True if this section needs facts from the research sources."
    )
    requires_citations: bool = Field(
        False, description="True if this section should cite the research sources."
    )
    requires_code: bool = Field(
        False, description="True if this section needs a code example."
    )
    tags: list[str] = Field(
        default_factory=list, description="Short topic tags, e.g. 'attention', 'complexity'."
    )


class Plan(BaseModel):
    blog_title: str
    audience: str = Field(..., description="Who this blog is for.")
    tone: str = Field(..., description="Writing tone (e.g., practical, crisp).")
    blog_kind: BlogKind = Field(..., description="Kind of post; shapes structure and tone.")
    constraints: list[str] = Field(
        default_factory=list,
        description="Hard requirements for the post, e.g. 'do not state benchmark numbers'.",
    )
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


class RouterDecision(BaseModel):
    needs_research: bool = Field(
        ..., description="True if the topic needs current, external, or citable sources."
    )
    mode: Mode = Field(
        ...,
        description="closed_book: no sources; hybrid: sources only for specific facts; open_book: claims rest on sources.",
    )
    queries: list[str] = Field(
        default_factory=list, description="Web search queries to run when research is needed."
    )


class EvidenceItem(BaseModel):
    title: str
    url: str
    published_at: str | None = None
    snippet: str | None = None


class EvidencePack(BaseModel):
    items: list[EvidenceItem] = Field(default_factory=list)

    def as_prompt_text(self) -> str:
        if not self.items:
            return "(no sources)"
        lines = []
        for index, item in enumerate(self.items, start=1):
            lines.append(f"[{index}] {item.title} - {item.url}")
            if item.snippet:
                lines.append(f"    {item.snippet}")
        return "\n".join(lines)
