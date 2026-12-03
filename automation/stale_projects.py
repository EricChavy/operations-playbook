"""Flag projects with no recent activity.

Reads a CSV export of the tracker with at least these columns:
``project_id, owner, status, last_activity`` (ISO date, YYYY-MM-DD).

Usage:
    python stale_projects.py tracker.csv --days 14
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from datetime import date, datetime
from typing import Iterable

CLOSED_STATUSES = {"closed", "archived", "lost"}


@dataclass(frozen=True)
class StaleProject:
    project_id: str
    owner: str
    status: str
    days_idle: int


def find_stale(rows: Iterable[dict[str, str]], today: date, threshold_days: int = 14) -> list[StaleProject]:
    """Return open projects idle for at least ``threshold_days``, worst first."""
    stale: list[StaleProject] = []
    for row in rows:
        status = (row.get("status") or "").strip().lower()
        if status in CLOSED_STATUSES:
            continue
        raw = (row.get("last_activity") or "").strip()
        if not raw:
            # No recorded activity is itself a data-quality failure.
            days = 10**6
        else:
            days = (today - datetime.strptime(raw, "%Y-%m-%d").date()).days
        if days >= threshold_days:
            stale.append(
                StaleProject(
                    project_id=row.get("project_id", "").strip(),
                    owner=row.get("owner", "").strip(),
                    status=status,
                    days_idle=days,
                )
            )
    return sorted(stale, key=lambda p: p.days_idle, reverse=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--days", type=int, default=14)
    args = parser.parse_args(argv)

    with open(args.csv_path, newline="", encoding="utf-8") as fh:
        stale = find_stale(csv.DictReader(fh), date.today(), args.days)

    if not stale:
        print("No stale projects.")
        return 0
    for p in stale:
        idle = "no activity logged" if p.days_idle >= 10**6 else f"{p.days_idle}d idle"
        print(f"{p.project_id}\t{p.owner}\t{p.status}\t{idle}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
