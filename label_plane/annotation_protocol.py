"""Blinded sampling contract for primary human annotation.

This module is intentionally provider-agnostic.  A task payload can be sent to
any annotation UI while the hidden experiment metadata remains in the source
manifest, not in the annotator-visible JSON.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
import random
from pathlib import Path
from typing import Any, Iterable, Mapping

from protocol.irr import validate_primary_irr_policy


_FORBIDDEN_FIELDS = frozenset({"variant", "defect_family", "oracle_label", "model_id", "artifact"})


@dataclass(frozen=True, slots=True)
class BlindedAnnotationTask:
    item_id: str
    presented_text: str
    rubric_version: str
    duplicate_subset: bool = False

    def __post_init__(self) -> None:
        if not self.item_id or not self.presented_text.strip():
            raise ValueError("blinded task requires item_id and presented text")
        if not self.rubric_version:
            raise ValueError("blinded task requires rubric_version")

    @classmethod
    def from_record(
        cls,
        record: Mapping[str, Any],
        *,
        duplicate_subset: bool = False,
        rubric_version: str = "rubric-v3",
    ) -> "BlindedAnnotationTask":
        item_id = str(record.get("episode_id") or record.get("item_id") or "")
        text = (
            record.get("presented_text")
            or record.get("requirement_text")
            or record.get("prompt")
            or ""
        )
        if not isinstance(text, str):
            raise ValueError("blinded task requires presented text as a text scalar")
        return cls(item_id=item_id, presented_text=text, rubric_version=rubric_version,
                   duplicate_subset=duplicate_subset)

    def to_annotation_payload(self) -> dict[str, Any]:
        payload = {
            "item_id": self.item_id,
            "presented_text": self.presented_text,
            "rubric_version": self.rubric_version,
            "duplicate_subset": self.duplicate_subset,
        }
        assert not _FORBIDDEN_FIELDS.intersection(payload)
        return payload



@dataclass(frozen=True, slots=True)
class BlindedOutcomeTask:
    """Primary H2 packet: final artifact plus independent reference constraints."""

    item_id: str
    generated_acceptance_criteria: str
    reference_constraints: tuple[str, ...]
    rubric_version: str = "rubric-v3"
    duplicate_subset: bool = False

    def __post_init__(self) -> None:
        if (not self.item_id or not isinstance(self.generated_acceptance_criteria, str)
                or not self.generated_acceptance_criteria.strip()):
            raise ValueError("outcome task requires item_id and generated artifact")
        if not self.reference_constraints or any(
            not isinstance(value, str) or not value.strip()
            for value in self.reference_constraints
        ):
            raise ValueError("outcome task requires non-empty reference constraints")
        if not self.rubric_version:
            raise ValueError("outcome task requires rubric_version")

    @classmethod
    def from_record(
        cls,
        record: Mapping[str, Any],
        *,
        duplicate_subset: bool = False,
        rubric_version: str = "rubric-v3",
    ) -> "BlindedOutcomeTask":
        item_id = str(record.get("episode_id") or record.get("item_id") or "")
        artifact = record.get("generated_acceptance_criteria")
        if artifact is None:
            artifact = record.get("artifact")
        if isinstance(artifact, Mapping) or isinstance(artifact, (list, tuple)):
            artifact = json.dumps(artifact, ensure_ascii=False, indent=2, sort_keys=True)
        if not isinstance(artifact, str):
            raise ValueError("outcome task requires generated artifact as text or a structured container")
        references = record.get("reference_constraints")
        if references is None:
            references = record.get("independent_reference_constraints")
        if isinstance(references, str):
            references = [references]
        if not isinstance(references, (list, tuple)):
            references = []
        return cls(
            item_id=item_id,
            generated_acceptance_criteria=artifact,
            reference_constraints=tuple(references),
            rubric_version=rubric_version,
            duplicate_subset=duplicate_subset,
        )

    def to_annotation_payload(self) -> dict[str, Any]:
        payload = {
            "item_id": self.item_id,
            "generated_acceptance_criteria": self.generated_acceptance_criteria,
            "reference_constraints": list(self.reference_constraints),
            "rubric_version": self.rubric_version,
            "duplicate_subset": self.duplicate_subset,
        }
        assert not _FORBIDDEN_FIELDS.intersection(payload)
        return payload


def validate_blinded_outcome_payload(payload: Mapping[str, Any]) -> None:
    """Reject primary outcome packets that leak terminal metadata."""

    leaked = _FORBIDDEN_FIELDS.intersection(payload)
    if leaked:
        raise ValueError(f"blinded outcome payload leaks experimental fields: {sorted(leaked)}")
    required = {
        "item_id",
        "generated_acceptance_criteria",
        "reference_constraints",
        "rubric_version",
        "duplicate_subset",
    }
    if set(payload) != required:
        raise ValueError("blinded outcome payload has an invalid field set")
    _validate_blinded_scalar_fields(payload, "generated_acceptance_criteria")
    references = payload["reference_constraints"]
    if not isinstance(references, list) or not references or any(
        not isinstance(value, str) or not value.strip() for value in references
    ):
        raise ValueError("blinded outcome payload requires reference constraints")


@dataclass(frozen=True, slots=True)
class BlindedOutputSmellTask:
    """Secondary task that exposes only the generated acceptance criteria."""

    item_id: str
    generated_acceptance_criteria: str
    rubric_version: str = "rubric-v3"
    duplicate_subset: bool = False

    def __post_init__(self) -> None:
        if not self.item_id or not self.generated_acceptance_criteria.strip():
            raise ValueError(
                "output-smell task requires item_id and generated acceptance criteria"
            )
        if not self.rubric_version:
            raise ValueError("output-smell task requires rubric_version")

    @classmethod
    def from_record(
        cls,
        record: Mapping[str, Any],
        *,
        duplicate_subset: bool = False,
        rubric_version: str = "rubric-v3",
    ) -> "BlindedOutputSmellTask":
        item_id = str(record.get("episode_id") or record.get("item_id") or "")
        generated = record.get(
            "generated_acceptance_criteria", record.get("artifact_text", "")
        )
        if isinstance(generated, Mapping):
            generated = json.dumps(generated, sort_keys=True)
        return cls(
            item_id=item_id,
            generated_acceptance_criteria=str(generated),
            rubric_version=rubric_version,
            duplicate_subset=duplicate_subset,
        )

    def to_annotation_payload(self) -> dict[str, Any]:
        payload = {
            "item_id": self.item_id,
            "generated_acceptance_criteria": self.generated_acceptance_criteria,
            "rubric_version": self.rubric_version,
            "duplicate_subset": self.duplicate_subset,
        }
        assert not _FORBIDDEN_FIELDS.intersection(payload)
        return payload


def validate_blinded_payload(payload: Mapping[str, Any]) -> None:
    """Reject payloads that would leak condition or terminal evidence."""

    leaked = _FORBIDDEN_FIELDS.intersection(payload)
    if leaked:
        raise ValueError(f"blinded payload leaks experimental fields: {sorted(leaked)}")
    for required in ("item_id", "presented_text", "rubric_version", "duplicate_subset"):
        if required not in payload:
            raise ValueError(f"blinded payload missing {required}")
    if set(payload) != {"item_id", "presented_text", "rubric_version", "duplicate_subset"}:
        raise ValueError("blinded payload has an invalid field set")
    _validate_blinded_scalar_fields(payload, "presented_text")


def _validate_blinded_scalar_fields(payload: Mapping[str, Any], text_field: str) -> None:
    for field in ("item_id", text_field, "rubric_version"):
        if not isinstance(payload[field], str) or not payload[field].strip():
            raise ValueError("blinded payload requires non-empty text scalar fields")
    if not isinstance(payload["duplicate_subset"], bool):
        raise ValueError("blinded payload duplicate_subset must be boolean")


def select_duplicate_subset(
    item_ids: Iterable[str], *, fraction: float = 0.20, seed: int = 0
) -> tuple[str, ...]:
    """Select a reproducible double-coded subset without looking at labels."""

    if not 0 < fraction <= 1:
        raise ValueError("duplicate subset fraction must be in (0, 1]")
    unique = sorted({str(item_id) for item_id in item_ids if str(item_id)})
    if not unique:
        return ()
    count = max(1, round(len(unique) * fraction))
    chooser = random.Random(seed)
    return tuple(sorted(chooser.sample(unique, min(count, len(unique)))))


def validate_duplicate_subset(annotations: Iterable[Any], duplicate_item_ids: Iterable[str]) -> None:
    """Require every prespecified duplicate item to have two primary coders."""

    expected = {str(item_id) for item_id in duplicate_item_ids}
    counts: dict[str, set[str]] = {}
    for annotation in annotations:
        if getattr(annotation, "source", "human_primary") != "human_primary":
            continue
        item_id = str(getattr(annotation, "item_id", ""))
        if item_id in expected:
            counts.setdefault(item_id, set()).add(str(annotation.annotator_id))
    missing = sorted(item_id for item_id in expected if len(counts.get(item_id, set())) < 2)
    if missing:
        raise ValueError(f"duplicate subset items must be double-coded: {missing}")




def _canonical_sha256(value: Any) -> str:
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def validate_annotation_packet_binding(
    tasks: list[dict[str, Any]], selection: Mapping[str, Any],
) -> None:
    """Check content/checksum binding, not authenticity or scientific validity."""
    if selection.get("annotation_tasks_sha256") != _canonical_sha256(tasks):
        raise ValueError("annotation packet binding missing or mismatched")
    body = {key: value for key, value in selection.items() if key != "selection_sha256"}
    if selection.get("selection_sha256") != _canonical_sha256(body):
        raise ValueError("annotation selection checksum mismatch")


def _selection_manifest(
    *,
    tasks: list[dict[str, Any]],
    item_count: int,
    duplicate_ids: set[str],
    fraction: float,
    seed: int,
    rubric_version: str,
    task_kind: str,
) -> dict[str, Any]:
    selection = {
        "schema_version": "annotation-selection/v1",
        "selection_method": "seeded_item_id_sampling_before_labels",
        "task_kind": task_kind,
        "item_count": item_count,
        "duplicate_subset_fraction": fraction,
        "duplicate_subset_seed": seed,
        "duplicate_item_count": len(duplicate_ids),
        "duplicate_item_ids": sorted(duplicate_ids),
        "rubric_version": rubric_version,
        "annotation_tasks_sha256": _canonical_sha256(tasks),
    }
    selection["selection_sha256"] = _canonical_sha256(selection)
    return selection


def freeze_blinded_tasks(
    records: Iterable[Mapping[str, Any]],
    *,
    fraction: float = 0.20,
    seed: int = 0,
    rubric_version: str = "rubric-v3",
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Create annotator packets and freeze duplicates before any labels exist."""

    rows = [dict(record) for record in records]
    if not rows:
        raise ValueError("annotation packet preparation requires records")
    item_ids = [row.get("episode_id") or row.get("item_id") or "" for row in rows]
    if any(not isinstance(item_id, str) or not item_id or item_id != item_id.strip()
           for item_id in item_ids) or len(set(item_ids)) != len(item_ids):
        raise ValueError("annotation records require unique, canonical non-empty string item IDs")
    duplicate_ids = set(select_duplicate_subset(item_ids, fraction=fraction, seed=seed))
    tasks = [
        BlindedAnnotationTask.from_record(
            row,
            duplicate_subset=item_id in duplicate_ids,
            rubric_version=rubric_version,
        ).to_annotation_payload()
        for row, item_id in zip(rows, item_ids)
    ]
    for task in tasks:
        validate_blinded_payload(task)
    tasks.sort(key=lambda task: str(task["item_id"]))
    return tasks, _selection_manifest(
        tasks=tasks,
        item_count=len(tasks),
        duplicate_ids=duplicate_ids,
        fraction=fraction,
        seed=seed,
        rubric_version=rubric_version,
        task_kind="requirement",
    )


def freeze_blinded_outcome_tasks(
    records: Iterable[Mapping[str, Any]],
    *,
    fraction: float = 0.20,
    seed: int = 0,
    rubric_version: str = "rubric-v3",
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Freeze primary outcome packets and duplicate assignment before labels."""

    rows = [dict(record) for record in records]
    if not rows:
        raise ValueError("outcome annotation preparation requires records")
    item_ids = [row.get("episode_id") or row.get("item_id") or "" for row in rows]
    if any(not isinstance(item_id, str) or not item_id or item_id != item_id.strip()
           for item_id in item_ids) or len(set(item_ids)) != len(item_ids):
        raise ValueError("outcome records require unique, canonical non-empty string item IDs")
    duplicate_ids = set(select_duplicate_subset(item_ids, fraction=fraction, seed=seed))
    tasks = [
        BlindedOutcomeTask.from_record(
            row,
            duplicate_subset=item_id in duplicate_ids,
            rubric_version=rubric_version,
        ).to_annotation_payload()
        for row, item_id in zip(rows, item_ids)
    ]
    for task in tasks:
        validate_blinded_outcome_payload(task)
    tasks.sort(key=lambda task: str(task["item_id"]))
    return tasks, _selection_manifest(
        tasks=tasks,
        item_count=len(tasks),
        duplicate_ids=duplicate_ids,
        fraction=fraction,
        seed=seed,
        rubric_version=rubric_version,
        task_kind="primary_outcome",
    )



def load_annotation_rubric(path: Path | str | None = None) -> dict[str, Any]:
    """Load the frozen human-label policy used by collection tooling."""

    rubric_path = Path(path) if path else Path(__file__).resolve().parents[1] / "tasks" / "annotation_rubric.json"
    payload = json.loads(rubric_path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != "human-annotation/v1":
        raise ValueError("unsupported annotation rubric")
    if not payload.get("labels") or not payload.get("missing_label_policy", {}).get("never_impute"):
        raise ValueError("annotation rubric must freeze labels and no-imputation policy")
    irr_policy = validate_primary_irr_policy(payload.get("primary_irr", {}))
    excluded = set(payload["missing_label_policy"].get("allowed", []))
    primary_labels = [label for label in payload["labels"] if label not in excluded]
    if irr_policy["level_of_measurement"] == "ordinal" and irr_policy["ordinal_order"] != primary_labels:
        raise ValueError(
            "primary IRR ordinal_order must match the rubric's non-missing labels exactly"
        )
    return payload


__all__ = [
    "BlindedAnnotationTask", "BlindedOutcomeTask", "BlindedOutputSmellTask",
    "freeze_blinded_outcome_tasks", "freeze_blinded_tasks", "load_annotation_rubric",
    "select_duplicate_subset", "validate_blinded_outcome_payload",
    "validate_blinded_payload", "validate_duplicate_subset",
    "validate_annotation_packet_binding",
]
