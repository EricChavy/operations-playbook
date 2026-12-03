"""Project ID validation and generation.

Convention: PREFIX_CLIENT_NNN, e.g. ``AB_ACME_001``.

- PREFIX: 2-4 uppercase letters (organisation code)
- CLIENT: 2-10 uppercase letters or digits (client code)
- NNN:    three-digit sequence, 001-999
"""

from __future__ import annotations

import re
from typing import Iterable

PROJECT_ID_RE = re.compile(r"^(?P<prefix>[A-Z]{2,4})_(?P<client>[A-Z0-9]{2,10})_(?P<seq>\d{3})$")


class InvalidProjectId(ValueError):
    """Raised when a project ID does not follow the convention."""


def parse(project_id: str) -> dict[str, str]:
    """Return the prefix, client and sequence parts of a valid project ID."""
    match = PROJECT_ID_RE.match(project_id)
    if not match or match.group("seq") == "000":
        raise InvalidProjectId(f"Invalid project ID: {project_id!r}")
    return match.groupdict()


def is_valid(project_id: str) -> bool:
    try:
        parse(project_id)
    except InvalidProjectId:
        return False
    return True


def next_id(prefix: str, client: str, existing: Iterable[str]) -> str:
    """Return the next free ID for a prefix and client combination."""
    highest = 0
    for pid in existing:
        if not is_valid(pid):
            continue
        parts = parse(pid)
        if parts["prefix"] == prefix and parts["client"] == client:
            highest = max(highest, int(parts["seq"]))
    if highest >= 999:
        raise InvalidProjectId(f"No sequence numbers left for {prefix}_{client}")
    candidate = f"{prefix}_{client}_{highest + 1:03d}"
    parse(candidate)  # validates prefix and client formats
    return candidate
