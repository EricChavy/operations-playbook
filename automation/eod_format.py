"""Format a daily EOD update from structured project data.

Output follows OPS-001: a flat numbered list, one line per project, bold
project names, and a "Needs you" section only when there are founder actions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class ProjectLine:
    project_id: str
    name: str
    status: str
    next_action: str
    due: str


@dataclass
class Decision:
    decision: str
    default: str
    by: str
    ready: str


@dataclass
class EodUpdate:
    day: date
    projects: list[ProjectLine] = field(default_factory=list)
    decisions: list[Decision] = field(default_factory=list)


def render(update: EodUpdate) -> str:
    lines = [f"EOD update: {update.day.isoformat()}", ""]
    for i, p in enumerate(update.projects, start=1):
        lines.append(f"{i}. **{p.project_id} {p.name}.** {p.status} Next: {p.next_action}, {p.due}.")
    if update.decisions:
        lines += ["", "**Needs you**", ""]
        for i, d in enumerate(update.decisions, start=1):
            lines.append(f"{i}. **{d.decision}** Default: {d.default}. By: {d.by}. Ready: {d.ready}.")
    return "\n".join(lines) + "\n"
