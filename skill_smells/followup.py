"""Re-analyse the 51-pair exploratory follow-up: ``python -m skill_smells.followup``."""
from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .stats import geometric_ratio, wilson

DATA = Path(__file__).resolve().parents[1] / "data/skill-smells/followup-51.json"


def load(path: Path = DATA) -> list[dict[str, Any]]:
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    if len({c["case"] for c in cases}) != len(cases) or len({c["sha256"] for c in cases}) != len(cases):
        raise ValueError("cases and source files must be unique")
    return cases


def summarise(cases: Sequence[dict[str, Any]]) -> dict[str, Any]:
    divergent = [c for c in cases if c["outcome"] != "same"]
    ratio = geometric_ratio([c["smelly_seconds"] for c in cases],
                            [c["clean_seconds"] for c in cases])
    return {
        "pairs": len(cases),
        "divergent": len(divergent),
        "divergence_rate": round(len(divergent) / len(cases), 3),
        "wilson_95": [round(x, 3) for x in wilson(len(divergent), len(cases))],
        "time_ratio": round(ratio[0], 2),
        "time_ratio_95": [round(x, 2) for x in ratio[1:]],
        "smelly_slower": sum(c["smelly_seconds"] > c["clean_seconds"] for c in cases),
        "divergent_gap_disclosed": sum(c["post_hoc"]["gap_disclosed"] for c in divergent),
        "divergent_literal_rule": sum(c["post_hoc"]["literal_rule"] for c in divergent),
    }


def report(cases: Sequence[dict[str, Any]]) -> dict[str, Any]:
    def pick(**want: Any) -> list[dict[str, Any]]:
        return [c for c in cases if all(c[k] == v for k, v in want.items())]
    refactor = pick(direction="refactor")
    return {
        "all": summarise(cases),
        "injection": summarise(pick(direction="injection")),
        "refactor": summarise(refactor),
        "refactor_without_literal_rules": summarise(
            [c for c in refactor if not c["post_hoc"]["literal_rule"]]),
        "same_answer_only": summarise(pick(outcome="same")),
        "without_runs_over_60s": summarise(
            [c for c in cases if max(c["clean_seconds"], c["smelly_seconds"]) <= 60]),
    }


if __name__ == "__main__":
    print(json.dumps(report(load()), indent=2))
