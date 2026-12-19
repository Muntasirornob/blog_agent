from __future__ import annotations

from pathlib import Path


def slugify(title: str) -> str:
    cleaned = "".join(c if c.isalnum() or c in (" ", "_", "-") else "" for c in title)
    return cleaned.strip().lower().replace(" ", "_") or "blog"


def save_markdown(markdown: str, title: str, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{slugify(title)}.md"
    path.write_text(markdown, encoding="utf-8")
    return path
