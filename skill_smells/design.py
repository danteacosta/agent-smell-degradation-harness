"""Allocate a fixed run budget and randomise its execution order."""
from __future__ import annotations

import hashlib
import json
import random
from collections.abc import Sequence

from .stats import exact_sign_p

ARMS = ("clean", "smelly", "placebo", "clean_rerun")


def power(
    skills: int, inputs: int, reps: int, effect: float, *,
    noise: float = 0.02, concentration: float = 0.5,
    sims: int = 2000, alpha: float = 0.05, seed: int = 0,
) -> float:
    """Share of simulated studies that detect excess divergence of smelly over placebo.

    Every skill draws its own divergence probability from a Beta distribution
    with mean ``noise + effect``. A small ``concentration`` makes skills nearly
    all-or-nothing, which is what near-deterministic models produce. Inputs of
    one skill share that probability, so extra inputs and repetitions sharpen
    the estimate for a skill without adding skills. The test is an exact sign
    test on one contrast per skill.
    """
    mean = noise + effect
    if not 0 < noise <= mean < 1 or min(skills, inputs, reps, sims) < 1:
        raise ValueError("invalid design or effect")
    rng, trials, hits = random.Random(seed), inputs * reps, 0
    draw = rng.random
    for _ in range(sims):
        up = down = 0
        for _ in range(skills):
            p = rng.betavariate(mean * concentration, (1 - mean) * concentration)
            q = rng.betavariate(noise * concentration, (1 - noise) * concentration)
            diff = sum((draw() < p) - (draw() < q) for _ in range(trials))
            up += diff > 0
            down += diff < 0
        hits += up > down and exact_sign_p(up, down) < alpha
    return hits / sims


def schedule(
    cases: Sequence[str], models: Sequence[str], reps: int, seed: int,
    arms: Sequence[str] = ARMS,
) -> list[dict[str, object]]:
    """Block-randomised order: each case x model x repetition runs every arm once.

    Blocks are shuffled, and arms are shuffled inside each block, so drift in
    provider load cannot line up with one arm. Without a recorded order, latency
    differences between arms cannot be interpreted.
    """
    for name, values in (("cases", cases), ("models", models), ("arms", arms)):
        if not values or len(set(values)) != len(values):
            raise ValueError(f"{name} must be non-empty and unique")
    if isinstance(reps, bool) or not isinstance(reps, int) or reps < 1:
        raise ValueError("reps must be a positive integer")
    rng = random.Random(seed)
    blocks = [(c, m, r) for c in cases for m in models for r in range(reps)]
    rng.shuffle(blocks)
    plan = []
    for block, (case, model, rep) in enumerate(blocks):
        for arm in rng.sample(list(arms), len(arms)):
            plan.append({"order": len(plan), "block": block, "case": case,
                         "model": model, "rep": rep, "arm": arm})
    return plan


def plan_digest(plan: Sequence[dict[str, object]]) -> str:
    """Hash to register before the first call."""
    return hashlib.sha256(
        json.dumps(list(plan), sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
