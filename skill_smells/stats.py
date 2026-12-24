"""Paired statistics in which the source skill is the unit of analysis."""
from __future__ import annotations

import math
import random
from collections.abc import Mapping, Sequence
from itertools import product
from math import comb


def wilson(successes: int, total: int, z: float = 1.959964) -> tuple[float, float]:
    if total < 1 or not 0 <= successes <= total:
        raise ValueError("need 0 <= successes <= total and total >= 1")
    p, zz = successes / total, z * z / total
    centre = (p + zz / 2) / (1 + zz)
    half = z * math.sqrt(p * (1 - p) / total + zz / (4 * total)) / (1 + zz)
    return centre - half, centre + half


def exact_sign_p(positive: int, negative: int) -> float:
    """Two-sided exact sign test; with binary pairs this is McNemar's exact test."""
    if min(positive, negative) < 0:
        raise ValueError("counts must be non-negative")
    n = positive + negative
    tail = sum(comb(n, i) for i in range(min(positive, negative) + 1))
    return min(1.0, 2 * tail / 2**n)


def cluster_sign_flip_p(contrasts: Mapping[str, Sequence[float]]) -> float:
    """Exact two-sided sign-flip test on one mean contrast per cluster (<= 20 clusters)."""
    means = [sum(v) / len(v) for v in contrasts.values() if v]
    if not 1 <= len(means) <= 20:
        raise ValueError("exact enumeration needs 1 to 20 non-empty clusters")
    observed = abs(sum(means))
    hits = sum(
        abs(sum(s * m for s, m in zip(signs, means))) >= observed - 1e-12
        for signs in product((1, -1), repeat=len(means))
    )
    return hits / 2 ** len(means)


def smallest_two_sided_p(clusters: int) -> float:
    """Best p-value a sign-flip test can reach: runs cannot buy more than clusters allow."""
    if clusters < 1:
        raise ValueError("clusters must be positive")
    return min(1.0, 2 / 2**clusters)


def geometric_ratio(
    numerator: Sequence[float], denominator: Sequence[float],
    draws: int = 10_000, seed: int = 0,
) -> tuple[float, float, float]:
    """Paired geometric mean ratio with a percentile bootstrap 95% interval."""
    if len(numerator) != len(denominator) or not numerator:
        raise ValueError("need equally long, non-empty samples")
    if min(*numerator, *denominator) <= 0:
        raise ValueError("times must be positive")
    logs = [math.log(a / b) for a, b in zip(numerator, denominator)]
    rng = random.Random(seed)
    boot = sorted(sum(rng.choices(logs, k=len(logs))) / len(logs) for _ in range(draws))
    return (math.exp(sum(logs) / len(logs)),
            math.exp(boot[int(0.025 * (draws - 1))]),
            math.exp(boot[int(0.975 * (draws - 1))]))
