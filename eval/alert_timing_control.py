"""Offline timing-vs-chance control for early alerts (descriptive, never H2 evidence).

StepShield (arXiv 2601.22136, preprint) reports a guardrail with high recall whose
alert timing was no better than random, because most alerts fired on benign
trajectories before any violation. ``eval.temporal_diagnostics`` reports one
first-alert stage and lead time per episode but does not separate them by terminal
label. This module joins its output with ``terminal_defect`` and tabulates the
first-alert stage and lead time separately for defective and nondefective episodes.
If the stage distributions look alike, an early alert carries timing information only
for the detector's coverage, not for the lost condition. Only prefix-complete first
alerts are counted. Nothing here approves a gate, estimates H2, or calls a provider.
"""
from __future__ import annotations

from statistics import median
from typing import Any, Iterable, Mapping

from eval.temporal_diagnostics import STAGES, analyze

SCHEMA_VERSION = "alert-timing-control/v1"


def _summary(episodes: list[Mapping[str, Any]], n_label: int) -> dict[str, Any]:
    stage_counts = {s: 0 for s in STAGES}
    lead: list[float] = []
    excluded = 0
    for e in episodes:
        if e["first_alert_stage"] is None:
            continue
        if not e["first_alert_prefix_complete"]:
            excluded += 1
            continue
        stage_counts[e["first_alert_stage"]] += 1
        lead.append(e["lead_time_ms"])
    alerted = sum(stage_counts.values())
    return {
        "episodes": n_label,
        "alerted_prefix_complete": alerted,
        "alerted_prefix_incomplete_excluded": excluded,
        "first_alert_stage_counts": stage_counts,
        "alert_rate_prefix_complete": alerted / n_label if n_label else None,
        "median_lead_time_ms": median(lead) if lead else None,
    }


def timing_by_label(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    rows = list(rows)
    report = analyze(rows)
    label = {r["episode_id"]: r["terminal_defect"] for r in rows}
    groups: dict[str, list[Mapping[str, Any]]] = {"defective": [], "nondefective": [], "unlabeled": []}
    for e in report["episodes"]:
        d = label[e["episode_id"]]
        groups["unlabeled" if d is None else "defective" if d else "nondefective"].append(e)
    return {
        "schema_version": SCHEMA_VERSION,
        "claim_level": "non_confirmatory_descriptive",
        "groups": {k: _summary(v, len(v)) for k, v in groups.items()},
        "note": "Similar first-alert stage profiles across defective and nondefective episodes "
        "indicate alert timing is not informative about the lost condition.",
        "approves_nothing": True,
    }
