from __future__ import annotations

from blog_agent.state import State


def reducer(state: State) -> dict:
    title = state["plan"].blog_title
    ordered = sorted(state["sections"], key=lambda s: s["task_id"])
    body = "\n\n".join(s["markdown"] for s in ordered).strip()
    return {"final": f"# {title}\n\n{body}\n"}
