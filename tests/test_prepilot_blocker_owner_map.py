from __future__ import annotations

import re
from pathlib import Path

from eval.prepilot_readiness import evaluate_launch_plan, load_launch_plan

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = ROOT / "data/prepilot/launch-plan.candidate.json"
MAP = ROOT / "docs/preregistration/2026-12-13-prepilot-blocker-owner-map.md"


def _mapped_blockers() -> list[str]:
    return re.findall(r"^\| `([^`]+)` \|", MAP.read_text(encoding="utf-8"), flags=re.M)


def test_owner_map_lists_exactly_the_current_blockers() -> None:
    report = evaluate_launch_plan(load_launch_plan(CANDIDATE))
    assert report["decision"] == "no_go"
    assert sorted(_mapped_blockers()) == sorted(report["blockers"])


def test_owner_map_does_not_claim_to_clear_anything() -> None:
    text = MAP.read_text(encoding="utf-8")
    assert "Nothing here clears a blocker" in text
    assert "authorizes provider spend" in text
