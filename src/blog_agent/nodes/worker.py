from __future__ import annotations

from collections.abc import Callable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

from blog_agent.prompts.research import format_research_context
from blog_agent.prompts.writer import WRITER_SYSTEM_PROMPT
from blog_agent.state import SectionResult, WorkerInput


def make_worker(llm: BaseChatModel) -> Callable[[WorkerInput], dict]:
    def worker(payload: WorkerInput) -> dict:
        task = payload["task"]
        plan = payload["plan"]
        bullets_text = "\n- " + "\n- ".join(task.bullets)
        research_context = format_research_context(payload["mode"], payload["evidence"])

        response = llm.invoke(
            [
                SystemMessage(content=WRITER_SYSTEM_PROMPT),
                HumanMessage(
                    content=(
                        f"Blog: {plan.blog_title}\n"
                        f"Audience: {plan.audience}\n"
                        f"Tone: {plan.tone}\n"
                        f"Topic: {payload['topic']}\n\n"
                        f"Section: {task.title}\n"
                        f"Section type: {task.section_type}\n"
                        f"Goal: {task.goal}\n"
                        f"Target words: {task.target_words}\n"
                        f"Citations required: {task.requires_citations}\n"
                        f"Bullets:{bullets_text}\n\n"
                        f"{research_context}\n"
                    )
                ),
            ]
        )
        result = SectionResult(task_id=task.id, markdown=response.content.strip())
        return {"sections": [result]}

    return worker
