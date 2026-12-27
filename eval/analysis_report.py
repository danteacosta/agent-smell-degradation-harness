from __future__ import annotations

from protocol.labels import exploratory_loss_label

import json
from pathlib import Path
from typing import Any

from protocol.metrics import average_precision as _average_precision

from baselines.compare import compare_baselines
from eval.runner import run_eval
from feature_plane import DeployableFeatureInput, extract_deployable_features
from protocol.paired_stats import (
    clustered_bootstrap_ci,
    paired_probability_of_superiority,
    summarize_binary_pairs,
    paired_permutation_pvalue,
)


def _summary_metrics(metrics: dict[str, Any]) -> dict[str, Any]:
    """Metrics snapshot without episode-level bulk."""
    return dict(metrics)


_SEVERITY_SCALE = {"low": 0.0, "medium": 1.0, "high": 2.0}


def _grouped_severities(episodes: list[dict[str, Any]]) -> dict[tuple[str, int], dict[str, Any]]:
    grouped: dict[tuple[str, int], dict[str, Any]] = {}
    for episode in episodes:
        key = (str(episode["intent_id"]), int(episode.get("replication_id", 0)))
        raw = episode.get("degradation_severity", 0)
        severity = float(raw) if isinstance(raw, (int, float)) else _SEVERITY_SCALE.get(str(raw), 0.0)
        slot = grouped.setdefault(key, {})
        slot[str(episode["variant"])] = severity
        slot["project_id"] = str(episode.get("project_id") or "")
    return grouped


def _superiority_rows(episodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Matched clean/smelly severities for the H1 primary estimand.

    Synthetic fixtures may lack project identity; the intent then stands in as
    its own cluster and the report says so through ``cluster_fallback``.
    """
    rows = []
    for (intent_id, _replication), variants in sorted(_grouped_severities(episodes).items()):
        if "clean" in variants and "smelly" in variants:
            rows.append({
                "intent_id": intent_id,
                "project_id": variants["project_id"] or f"intent:{intent_id}",
                "clean_severity": variants["clean"],
                "defective_severity": variants["smelly"],
            })
    return rows


def _ordinal_deltas(episodes: list[dict[str, Any]]) -> dict[str, list[float]]:
    grouped = _grouped_severities(episodes)
    by_intent: dict[str, list[float]] = {}
    for (intent_id, _replication), variants in grouped.items():
        if "clean" in variants and "smelly" in variants:
            by_intent.setdefault(intent_id, []).append(variants["clean"] - variants["smelly"])
    return by_intent


def _h2_pr_auc(episodes: list[dict[str, Any]], *, family: str = "provenance") -> float:
    scores: list[float] = []
    labels: list[int] = []
    for episode in episodes:
        features = extract_deployable_features(
            DeployableFeatureInput.from_episode(episode), episode["provenance_path"]
        )
        provenance = features["provenance"]
        if family == "static":
            scores.append(float(features["static"]["requirement_length"]))
        else:
            scores.append(float(provenance["constraint_count"] == 0))
        labels.append(exploratory_loss_label(episode))
    return _average_precision(scores, labels)


def build_analysis_report(work_dir: Path) -> dict[str, Any]:
    """Run happy + smell-blind evals and assemble effect/observability report."""
    work_dir.mkdir(parents=True, exist_ok=True)

    happy_dir = work_dir / "happy"
    smell_blind_dir = work_dir / "smell_blind"

    happy_metrics, _happy_episodes = run_eval(
        failure_mode=None,
        output_path=happy_dir / "metrics.json",
        traces_dir=happy_dir / "traces",
        episodes_path=happy_dir / "episodes.jsonl",
    )
    smell_blind_metrics, smell_blind_episodes = run_eval(
        failure_mode="smell-blind",
        output_path=smell_blind_dir / "metrics.json",
        traces_dir=smell_blind_dir / "traces",
        episodes_path=smell_blind_dir / "episodes.jsonl",
    )

    baselines = compare_baselines(smell_blind_episodes)
    provenance_auroc = baselines["provenance_semantic"]["auroc"]
    operational_auroc = baselines["operational"]["auroc"]

    paired_stats = summarize_binary_pairs(smell_blind_episodes)
    ordinal_deltas = _ordinal_deltas(smell_blind_episodes)
    cluster_means = [
        sum(values) / len(values) for values in ordinal_deltas.values() if values
    ]
    ordinal_delta = sum(cluster_means) / len(cluster_means) if cluster_means else 0.0
    # One intent cluster resamples to itself: the "interval" would be zero-width.
    if len(cluster_means) >= 2:
        ordinal_ci = clustered_bootstrap_ci(ordinal_deltas)
        ordinal_ci_status = "intent_cluster_bootstrap"
    else:
        ordinal_ci = (None, None)
        ordinal_ci_status = "unavailable_fewer_than_two_intent_clusters"
    ordinal_p = paired_permutation_pvalue(ordinal_deltas)
    superiority_rows = _superiority_rows(smell_blind_episodes)
    superiority = paired_probability_of_superiority(superiority_rows) if superiority_rows else None
    if superiority is not None:
        fallback = any(row["project_id"].startswith("intent:") for row in superiority_rows)
        superiority["cluster_fallback"] = fallback
        if fallback:
            # Intents standing in for projects overstate independence.
            superiority["valid_for_inference"] = False
    provenance_pr_auc = _h2_pr_auc(smell_blind_episodes, family="provenance")
    deployable_pr_auc = _h2_pr_auc(smell_blind_episodes, family="static")

    return {
        "analysis_scope": "synthetic_demonstration_only",
        "confirmatory_eligible": False,
        "metric_definition": "non_interpolated_average_precision/v2",
        "limitations": [
            "Fixed synthetic fixtures and injected failures; no empirical H1/H2 claim.",
            "Legacy estimand names are demonstration fields, not confirmatory estimates.",
            "Scores use full synthetic traces and oracle-derived labels, not held-out human pre-final labels.",
        ],
        "happy": _summary_metrics(happy_metrics),
        "smell_blind": _summary_metrics(smell_blind_metrics),
        "effect_detected": smell_blind_metrics["paired_degradation_rate"] > 0,
        "baselines": baselines,
        "observability_gate_passed": provenance_auroc >= operational_auroc,
        "paired_stats": paired_stats,
        "estimands": {
            "H1.paired_probability_of_superiority": superiority,
            "H1.ordinal_delta": {
                "role": "descriptive_secondary",
                "value": ordinal_delta,
                "ci95": {"low": ordinal_ci[0], "high": ordinal_ci[1]},
                "ci95_status": ordinal_ci_status,
                "cluster_count": len(cluster_means),
                "paired_permutation_pvalue": ordinal_p,
                "cluster": "intent_id",
            },
            "H2.pre_final_pr_auc": {
                "provenance": provenance_pr_auc,
                "deployable_baseline": deployable_pr_auc,
                "primary_metric": "PR-AUC",
                "grouping": "intent_id",
            },
        },
    }


def write_analysis_report(
    work_dir: Path,
    output_path: Path,
) -> dict[str, Any]:
    report = build_analysis_report(work_dir)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    work_dir = repo_root / "eval" / ".analysis_work"
    output_path = repo_root / "eval" / "analysis_report.json"
    write_analysis_report(work_dir, output_path)


if __name__ == "__main__":
    main()
