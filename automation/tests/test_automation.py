import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import eod_format  # noqa: E402
import project_ids  # noqa: E402
import stale_projects  # noqa: E402


# --- project_ids -----------------------------------------------------------

@pytest.mark.parametrize("pid", ["AB_ACME_001", "FFG_CLIENT1_999", "XY_A1_010"])
def test_valid_ids(pid):
    assert project_ids.is_valid(pid)


@pytest.mark.parametrize(
    "pid", ["ab_acme_001", "AB_ACME_1", "AB_ACME_000", "A_ACME_001", "AB-ACME-001", "AB_ACME_0011", ""]
)
def test_invalid_ids(pid):
    assert not project_ids.is_valid(pid)


def test_parse_returns_parts():
    assert project_ids.parse("AB_ACME_007") == {"prefix": "AB", "client": "ACME", "seq": "007"}


def test_next_id_increments_per_client():
    existing = ["AB_ACME_001", "AB_ACME_002", "AB_OTHER_005", "garbage"]
    assert project_ids.next_id("AB", "ACME", existing) == "AB_ACME_003"
    assert project_ids.next_id("AB", "NEWCO", existing) == "AB_NEWCO_001"


def test_next_id_exhausted():
    with pytest.raises(project_ids.InvalidProjectId):
        project_ids.next_id("AB", "ACME", ["AB_ACME_999"])


def test_next_id_rejects_bad_client():
    with pytest.raises(project_ids.InvalidProjectId):
        project_ids.next_id("AB", "bad client", [])


# --- stale_projects --------------------------------------------------------

TODAY = date(2026, 12, 3)


def row(pid, status, last):
    return {"project_id": pid, "owner": "o", "status": status, "last_activity": last}


def test_finds_stale_and_sorts_worst_first():
    rows = [row("A_X_001", "open", "2026-11-01"), row("A_X_002", "open", "2026-11-18"), row("A_X_003", "open", "2026-12-01")]
    result = stale_projects.find_stale(rows, TODAY, 14)
    assert [p.project_id for p in result] == ["A_X_001", "A_X_002"]


def test_ignores_closed():
    assert stale_projects.find_stale([row("A_X_001", "Closed", "2020-01-01")], TODAY) == []


def test_missing_activity_is_flagged_first():
    rows = [row("A_X_001", "open", "2026-01-01"), row("A_X_002", "open", "")]
    result = stale_projects.find_stale(rows, TODAY)
    assert result[0].project_id == "A_X_002"


def test_boundary_is_inclusive():
    assert len(stale_projects.find_stale([row("A_X_001", "open", "2026-11-19")], TODAY, 14)) == 1


# --- eod_format ------------------------------------------------------------

def test_eod_without_decisions_has_no_needs_you():
    out = eod_format.render(
        eod_format.EodUpdate(TODAY, [eod_format.ProjectLine("A_X_001", "Acme", "On track.", "ship", "Fri")])
    )
    assert "1. **A_X_001 Acme.** On track. Next: ship, Fri." in out
    assert "Needs you" not in out


def test_eod_with_decisions():
    out = eod_format.render(
        eod_format.EodUpdate(
            TODAY,
            [eod_format.ProjectLine("A_X_001", "Acme", "Proof sent.", "approve", "Mon")],
            [eod_format.Decision("Approve quote.", "send at current margin", "Mon 10:00", "draft + quote")],
        )
    )
    assert "**Needs you**" in out
    assert "1. **Approve quote.** Default: send at current margin." in out
