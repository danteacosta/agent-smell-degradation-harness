"""Decide whether the evidence an agent sees fixes the answer to a query.

The verdict is relative to an explicit, finite set of candidate rules. It says
nothing about rules outside that set, so report the set with every verdict.
"""
from __future__ import annotations

import decimal
from collections.abc import Callable, Hashable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import Enum
from typing import Any

Rule = Callable[[Any], Hashable]


class State(str, Enum):
    UNIQUE_RULE = "unique_rule"          # one rule survives: answer
    OUTPUT_DETERMINED = "output_determined"  # several survive and agree: answer
    INDETERMINATE = "indeterminate"      # several survive and disagree: ask or disclose
    CONTRADICTION = "contradiction"      # none survives: report the conflict


@dataclass(frozen=True)
class Verdict:
    state: State
    surviving: tuple[str, ...]
    outputs: Mapping[str, Hashable]

    @property
    def answerable(self) -> bool:
        return self.state in (State.UNIQUE_RULE, State.OUTPUT_DETERMINED)


def classify(
    rules: Mapping[str, Rule],
    examples: Iterable[tuple[Any, Hashable]],
    query: Any,
) -> Verdict:
    """Keep the rules that reproduce every example, then compare them on ``query``."""
    if not rules:
        raise ValueError("at least one candidate rule is required")
    observed = list(examples)
    surviving = tuple(
        name for name, rule in rules.items()
        if all(rule(given) == expected for given, expected in observed)
    )
    outputs = {name: rules[name](query) for name in surviving}
    if not surviving:
        state = State.CONTRADICTION
    elif len(surviving) == 1:
        state = State.UNIQUE_RULE
    elif len(set(outputs.values())) == 1:
        state = State.OUTPUT_DETERMINED
    else:
        state = State.INDETERMINATE
    return Verdict(state, surviving, outputs)


def find_inputs(
    clean: Rule, admissible: Mapping[str, Rule], pool: Sequence[Any]
) -> tuple[list[Any], list[Any]]:
    """Split ``pool`` into witnesses (rules disagree) and neutral controls (all agree).

    ``admissible`` holds every reading the smelly wording permits. It must allow
    the clean behaviour somewhere; otherwise the edit changed the rule instead of
    blurring it, and the pair measures compliance with a different instruction.
    """
    if not admissible:
        raise ValueError("list the readings the smelly text permits")
    witnesses, controls = [], []
    for item in pool:
        values = {rule(item) for rule in admissible.values()}
        if clean(item) not in values:
            raise ValueError(f"smelly readings exclude the clean behaviour on {item!r}")
        (controls if len(values) == 1 else witnesses).append(item)
    return witnesses, controls


def decimal_rounding_rules(places: int = 1) -> dict[str, Rule]:
    """The eight rounding modes of :mod:`decimal`, applied to decimal strings.

    Inputs must be strings. ``10.65`` as a float is slightly above the tie, so the
    built-in ``round(10.65, 1)`` gives 10.7 while ROUND_HALF_EVEN on the decimal
    gives 10.6.
    """
    step = decimal.Decimal(1).scaleb(-places)

    def make(mode: str) -> Rule:
        def rule(text: Any) -> decimal.Decimal:
            if not isinstance(text, str):
                raise TypeError("pass decimal strings, not floats")
            return decimal.Decimal(text).quantize(step, rounding=mode)
        return rule

    return {mode: make(mode) for mode in (
        decimal.ROUND_CEILING, decimal.ROUND_DOWN, decimal.ROUND_FLOOR,
        decimal.ROUND_HALF_DOWN, decimal.ROUND_HALF_EVEN, decimal.ROUND_HALF_UP,
        decimal.ROUND_UP, decimal.ROUND_05UP,
    )}
