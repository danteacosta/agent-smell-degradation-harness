"""Verify a private annotation handoff against a separately retained receipt."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from label_plane.annotation_protocol import (  # noqa: E402
    validate_annotation_packet_binding,
    validate_blinded_outcome_payload,
    validate_blinded_payload,
)
from scripts.prepare_blinded_annotation import _assert_private, _unique_json_object  # noqa: E402


def verify_handoff(tasks_path: Path, manifest_path: Path, expected_sha256: str) -> dict:
    """Read only; the caller must obtain expected_sha256 from a trusted receipt."""
    for path in (tasks_path, manifest_path):
        _assert_private(path)
    if re.fullmatch(r"[0-9a-f]{64}", expected_sha256) is None:
        raise ValueError("expected selection checksum must be 64 lowercase hexadecimal characters")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"),
                          object_pairs_hook=_unique_json_object)
    if not isinstance(manifest, dict) or manifest.get("schema_version") != "annotation-selection/v1":
        raise ValueError("unsupported annotation selection manifest")
    if manifest.get("selection_sha256") != expected_sha256:
        raise ValueError("selection does not match the separately retained receipt")
    raw = tasks_path.read_text(encoding="utf-8")
    tasks = ([json.loads(line, object_pairs_hook=_unique_json_object)
              for line in raw.splitlines() if line.strip()]
             if tasks_path.suffix.lower() == ".jsonl" else
             json.loads(raw, object_pairs_hook=_unique_json_object))
    if not isinstance(tasks, list) or not tasks or not all(isinstance(t, dict) for t in tasks):
        raise ValueError("annotation handoff requires a non-empty packet array or JSONL objects")
    kind = manifest.get("task_kind")
    if kind not in ("requirement", "primary_outcome"):
        raise ValueError("unsupported annotation task kind")
    validator = validate_blinded_payload if kind == "requirement" else validate_blinded_outcome_payload
    for task in tasks:
        validator(task)
    ids = [task["item_id"] for task in tasks]
    if len(set(ids)) != len(ids) or any(value != value.strip() for value in ids):
        raise ValueError("annotation packet IDs must be unique and canonical")
    duplicates = sorted(task["item_id"] for task in tasks if task["duplicate_subset"])
    if (type(manifest.get("item_count")) is not int or manifest["item_count"] != len(tasks)
            or type(manifest.get("duplicate_item_count")) is not int
            or manifest["duplicate_item_count"] != len(duplicates)
            or manifest.get("duplicate_item_ids") != duplicates
            or any(task["rubric_version"] != manifest.get("rubric_version") for task in tasks)):
        raise ValueError("annotation selection metadata does not match the visible packets")
    validate_annotation_packet_binding(tasks, manifest)
    return {"status": "binding_verified", "task_kind": kind, "item_count": len(tasks),
            "duplicate_item_count": len(duplicates), "selection_sha256": expected_sha256}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--expected-selection-sha256", required=True,
                        help="selection_sha256 from the separately retained preparation receipt")
    args = parser.parse_args()
    try:
        result = verify_handoff(args.tasks, args.manifest, args.expected_selection_sha256)
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f"error: {error}\n")
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
