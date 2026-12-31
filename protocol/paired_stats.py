from __future__ import annotations

import math
import random
from collections.abc import Mapping, Sequence
from numbers import Real
from typing import Any


def _finite(value: Any) -> float:
    """Return a finite real number; reject bool, strings, NaN and infinity.

    A NaN delta makes every randomization comparison false, which would report
    the smallest attainable p-value as if it were strong evidence.
    """
    if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(float(value)):
        raise ValueError(f"paired statistics require finite real numbers, got {value!r}")
    return float(value)


def _draw_count(value: Any, name: str) -> int:
    """Return a positive integer draw count; reject bool, float, string and <1.

    Silently coercing ``n_boot=0`` to one draw would report a zero-width
    interval as if it were an estimate of uncertainty.
    """
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer, got {value!r}")
    return value


def paired_proportion_diff(clean_pass_rate: float, smelly_pass_rate: float) -> float:
    """Difference in pass rates: clean minus smelly.

    Both rates must be finite real numbers in [0, 1]; a NaN or out-of-range rate
    would otherwise propagate into the reported effect unchanged.
    """
    clean, smelly = _finite(clean_pass_rate), _finite(smelly_pass_rate)
    if not (0.0 <= clean <= 1.0 and 0.0 <= smelly <= 1.0):
        raise ValueError("pass rates must lie in [0, 1]")
    return clean - smelly


def ordinal_paired_delta(
    clean_severity: Sequence[float],
    defective_severity: Sequence[float],
) -> float:
    """Mean paired ordinal severity delta (clean minus defective).

    Replications are repeated measures of the same intent; callers should
    provide pairs in the same intent/replication order and cluster the result
    for uncertainty estimation with :func:`clustered_bootstrap_ci`.
    """

    if len(clean_severity) != len(defective_severity):
        raise ValueError("paired ordinal samples must have equal lengths")
    if not clean_severity:
        # A zero delta for zero pairs would read as "no effect" rather than "no data".
        raise ValueError("ordinal paired delta requires at least one pair")
    return sum(_finite(clean) - _finite(defective) for clean, defective in zip(clean_severity, defective_severity)) / len(clean_severity)


def bootstrap_ci(
    values: list[float],
    n_boot: int = 200,
    seed: int = 0,
) -> tuple[float, float]:
    """Simple percentile bootstrap CI for the mean of values."""
    n_boot = _draw_count(n_boot, "n_boot")
    values = [_finite(value) for value in values]
    if not values:
        return (0.0, 0.0)

    rng = random.Random(seed)
    n = len(values)
    boot_means = sorted(
        sum(rng.choice(values) for _ in range(n)) / n for _ in range(n_boot)
    )
    low_idx = max(0, int(0.025 * (n_boot - 1)))
    high_idx = min(n_boot - 1, int(0.975 * (n_boot - 1)))
    return (boot_means[low_idx], boot_means[high_idx])


def _cluster_means(values: Mapping[str, Sequence[float]]) -> list[float]:
    means: list[float] = []
    for cluster_id in sorted(values):
        cluster = [_finite(value) for value in values[cluster_id]]
        if cluster:
            means.append(sum(cluster) / len(cluster))
    return means


def clustered_bootstrap_ci(
    values: Mapping[str, Sequence[float]],
    n_boot: int = 2000,
    seed: int = 0,
) -> tuple[float, float]:
    """Bootstrap a mean while resampling intent clusters, not episodes.

    Each intent contributes one cluster mean per draw, so five replications of
    one intent cannot masquerade as five independent observations.

    Callers must check for at least two non-empty clusters first: an empty
    mapping returns ``(0.0, 0.0)`` and a single cluster resamples to itself, so
    both yield a zero-width "interval" that is not uncertainty evidence.  Report
    an ``unavailable_*`` status instead, as the in-repo callers do.
    """

    draws = _draw_count(n_boot, "n_boot")
    clusters = _cluster_means(values)
    if not clusters:
        return (0.0, 0.0)
    rng = random.Random(seed)
    boot_means = sorted(
        sum(rng.choice(clusters) for _ in clusters) / len(clusters)
        for _ in range(draws)
    )
    low_idx = max(0, int(0.025 * (draws - 1)))
    high_idx = min(draws - 1, int(0.975 * (draws - 1)))
    return (boot_means[low_idx], boot_means[high_idx])


def paired_permutation_pvalue(
    deltas: Sequence[float] | Mapping[str, Sequence[float]],
    *,
    n_perm: int = 5000,
    seed: int = 0,
) -> float:
    """Two-sided paired randomization p-value by deterministic sign flips.

    A mapping preserves the intent clusters in the input and is flattened in
    stable key order.  The finite-sample +1 correction prevents an impossible
    zero p-value while retaining exact ``1.0`` for an all-zero effect.
    """

    if isinstance(deltas, Mapping):
        # Reduce repeated measurements to one intent-level contrast before
        # randomization.  Otherwise an intent with five replications would
        # receive five times the weight of an intent with one replication.
        ordered = [
            sum(_finite(value) for value in deltas[key]) / len(deltas[key])
            for key in sorted(deltas)
            if deltas[key]
        ]
    else:
        ordered = [_finite(value) for value in deltas]
    if not ordered:
        return 1.0
    observed = abs(sum(ordered) / len(ordered))
    if observed == 0.0:
        return 1.0
    rng = random.Random(seed)
    draws = _draw_count(n_perm, "n_perm")
    extreme = 0
    for _ in range(draws):
        randomized = sum(value if rng.getrandbits(1) else -value for value in ordered) / len(ordered)
        if abs(randomized) >= observed:
            extreme += 1
    return (extreme + 1) / (draws + 1)


def paired_probability_of_superiority(
    pairs: Sequence[Mapping[str, Any]],
    *,
    n_boot: int = 2000,
    n_perm: int = 5000,
    seed: int = 0,
) -> dict[str, Any]:
    """H1 primary estimand: paired probability that the defective arm is worse.

    Each row is one matched observation with ``intent_id``, ``project_id``,
    ``clean_severity`` and ``defective_severity`` on the ordinal scale where a
    larger value is worse (0 none ... 3 severe).  A pair scores 1 when the
    defective variant is worse, 0.5 on a tie and 0 when it is better.

    Replications are averaged within their intent first, so each source intent
    has equal weight.  The estimate is the mean intent score; 0.5 means no
    paired effect and values above 0.5 support H1.  The interval resamples
    projects (cluster bootstrap), and the p-value flips the sign of each
    intent's centered score. This is a Monte Carlo sign-flip test requiring
    independently exchangeable arm labels across intents; project bootstrap
    does not establish that assumption. Project-dependent intents require a
    prospectively justified exchangeability scheme before confirmatory use.
    See Winkler et al. (2015), doi:10.1016/j.neuroimage.2015.05.092.
    Fewer than two projects yields no interval. The compatibility flag
    ``valid_for_inference`` checks this count only, not scientific validity.
    """

    n_boot = _draw_count(n_boot, "n_boot")
    n_perm = _draw_count(n_perm, "n_perm")
    by_intent: dict[str, list[float]] = {}
    project_of: dict[str, str] = {}
    for row in pairs:
        intent, project = row.get("intent_id"), row.get("project_id")
        if not all(isinstance(value, str) and value.strip() for value in (intent, project)):
            raise ValueError("each pair requires nonempty text intent_id and project_id")
        intent, project = intent.strip(), project.strip()
        if project_of.setdefault(intent, project) != project:
            raise ValueError(f"intent {intent} appears in more than one project")
        clean, defective = row.get("clean_severity"), row.get("defective_severity")
        for value in (clean, defective):
            if type(value) not in (int, float) or value not in (0, 1, 2, 3):
                raise ValueError("severities must be numeric ordinal ratings in {0, 1, 2, 3}")
        if defective > clean:
            score = 1.0
        elif defective == clean:
            score = 0.5
        else:
            score = 0.0
        by_intent.setdefault(intent, []).append(score)

    intents = sorted(by_intent)
    intent_score = {key: sum(by_intent[key]) / len(by_intent[key]) for key in intents}
    projects: dict[str, list[str]] = {}
    for intent in intents:
        projects.setdefault(project_of[intent], []).append(intent)
    all_scores = [score for scores in by_intent.values() for score in scores]
    estimate = sum(intent_score.values()) / len(intents) if intents else None

    interval: dict[str, float | None] = {"low": None, "high": None}
    if len(projects) >= 2:
        rng = random.Random(seed)
        project_ids = sorted(projects)
        draws: list[float] = []
        for _ in range(n_boot):
            sampled = [intent_score[i] for p in (rng.choice(project_ids) for _ in project_ids) for i in projects[p]]
            draws.append(sum(sampled) / len(sampled))
        draws.sort()
        interval = {
            "low": draws[max(0, int(0.025 * (len(draws) - 1)))],
            "high": draws[min(len(draws) - 1, int(0.975 * (len(draws) - 1)))],
        }

    centered = {key: [intent_score[key] - 0.5] for key in intents}
    return {
        "estimand": "paired_probability_of_superiority/v1",
        "direction": "values above 0.5 mean the defective variant is worse",
        "estimate": estimate,
        "ci95_project_cluster": interval,
        "paired_randomization_pvalue": paired_permutation_pvalue(centered, n_perm=n_perm, seed=seed) if intents else None,
        "n_pairs": len(all_scores),
        "n_intents": len(intents),
        "n_projects": len(projects),
        "pair_outcomes": {
            "defective_worse": sum(1 for s in all_scores if s == 1.0),
            "tie": sum(1 for s in all_scores if s == 0.5),
            "defective_better": sum(1 for s in all_scores if s == 0.0),
        },
        "valid_for_inference": len(projects) >= 2,
    }


def export_paired_stats(
    clean_pass_rate: float,
    smelly_pass_rate: float,
    pair_outcomes: list[float] | None = None,
) -> dict[str, Any]:
    """Compatibility helper: descriptive rates only; identities are unavailable.

    Binary degradation indicators cannot reconstruct signed pair differences.
    Use summarize_binary_pairs for project-aware diagnostic uncertainty.
    """
    report: dict[str, Any] = {
        "schema_version": "binary-descriptive/v2",
        "analysis_scope": "descriptive_only",
        "confirmatory_eligible": False,
        "clean_pass_rate": clean_pass_rate,
        "smelly_pass_rate": smelly_pass_rate,
        "proportion_diff": paired_proportion_diff(clean_pass_rate, smelly_pass_rate),
        "uncertainty_status": "unavailable_without_project_identity",
    }
    if pair_outcomes is not None:
        if any(type(v) not in (int, float) or v not in (0, 1) for v in pair_outcomes):
            raise ValueError("degradation indicators must be zero or one")
        report["paired_degradation_rate"] = (
            sum(pair_outcomes) / len(pair_outcomes) if pair_outcomes else None
        )
    return report


_PAIR_DIMENSIONS = (
    "experiment_id", "run_id", "replication_id", "project_id", "workload_id",
    "configuration_id", "policy",
)


def group_binary_pairs(episodes: Sequence[Mapping[str, Any]]) -> dict[tuple, dict[str, bool]]:
    """Strict descriptive pairing for legacy binary reports, not H1/H2 inference.

    Old records may omit identity dimensions uniformly. Duplicate identities or
    missing arms cannot be recovered by guessing and are rejected. The planned
    behavioral analyzer is the appropriate path for incomplete observations.
    """
    groups: dict[tuple, dict[str, bool]] = {}
    identity_shape = None
    for episode in episodes:
        shape = tuple(field in episode for field in _PAIR_DIMENSIONS) + ("provider_meta" in episode,)
        if identity_shape is not None and shape != identity_shape:
            raise ValueError("mixed legacy/identified episode records")
        identity_shape = shape
        for field in ("intent_id", "task_family"):
            if not isinstance(episode.get(field), str) or not episode[field]:
                raise ValueError("intent_id and task_family must be nonempty strings")
        dimensions = []
        for field in _PAIR_DIMENSIONS:
            value = episode.get(field)
            if field in episode and (type(value) not in (str, int) or (not value and field != "project_id" and value != 0)):
                raise ValueError("invalid episode identity dimension")
            # Type tags prevent integer/string replication IDs from collapsing.
            dimensions.append((type(value).__name__, value))
        provider = episode.get("provider_meta", {})
        if not isinstance(provider, Mapping):
            raise ValueError("provider_meta must be an object")
        provider_key = tuple(provider.get(f) for f in ("provider", "model"))
        if any(v is not None and not isinstance(v, str) for v in provider_key):
            raise ValueError("invalid provider/model identity")
        variant, passed = episode.get("variant"), episode.get("oracle_passed")
        if variant not in {"clean", "smelly"} or type(passed) is not bool:
            raise ValueError("legacy pairing requires clean/smelly and Boolean outcomes")
        if episode.get("behavior_status", "passed") not in {"passed", "failed"}:
            raise ValueError("incomplete behavior requires the planned diagnostic analyzer")
        key = (episode["intent_id"], episode["task_family"], *dimensions, *provider_key)
        pair = groups.setdefault(key, {})
        if variant in pair:
            raise ValueError("duplicate episode identity; provide distinct replication IDs")
        pair[variant] = passed
    if any(set(pair) != {"clean", "smelly"} for pair in groups.values()):
        raise ValueError("missing paired variant; use the planned diagnostic analyzer")
    return groups


def pair_degradation_outcomes(episodes: list[dict[str, Any]]) -> list[float]:
    """Per complete identified pair: 1 when clean passes and smelly fails."""
    pair_results = group_binary_pairs(episodes)

    outcomes: list[float] = []
    for results in pair_results.values():
        degraded = results["clean"] and not results["smelly"]
        outcomes.append(1.0 if degraded else 0.0)
    return outcomes


def summarize_binary_pairs(episodes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Signed paired contrasts, with separate equal-project diagnostic summary."""
    pairs = group_binary_pairs(episodes)
    if not pairs:
        raise ValueError("no complete binary pairs")
    n = len(pairs)
    clean = sum(p["clean"] for p in pairs.values()) / n
    smelly = sum(p["smelly"] for p in pairs.values()) / n
    deltas = [int(p["clean"]) - int(p["smelly"]) for p in pairs.values()]
    report = export_paired_stats(clean, smelly)
    report.update(pair_count=n, paired_degradation_rate=sum(d > 0 for d in deltas) / n,
                  paired_improvement_rate=sum(d < 0 for d in deltas) / n)
    # group_binary_pairs type-tags optional identity dimensions.
    project_index = 2 + _PAIR_DIMENSIONS.index("project_id")
    clusters: dict[str, list[float]] = {}
    for key, delta in zip(pairs, deltas):
        kind, project = key[project_index]
        if kind != "str" or not project.strip():
            report["uncertainty_status"] = "unavailable_without_project_identity"
            return report
        clusters.setdefault(project, []).append(delta)
    means = _cluster_means(clusters)
    report["project_count"] = len(means)
    report["project_mean_difference"] = sum(means) / len(means)
    if len(means) < 2:
        report["uncertainty_status"] = "unavailable_fewer_than_two_projects"
    else:
        low, high = clustered_bootstrap_ci(clusters)
        report["project_mean_difference_ci"] = {"low": low, "high": high}
        report["uncertainty_status"] = "diagnostic_project_bootstrap"
        report["bootstrap"] = {"unit": "project_id", "draws": 2000, "seed": 0,
                               "level": 0.95, "weighting": "equal_project"}
    return report
