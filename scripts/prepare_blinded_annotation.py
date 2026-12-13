"""Prepare private, blinded annotation tasks with a frozen duplicate subset."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from label_plane.annotation_protocol import (  # noqa: E402
    freeze_blinded_outcome_tasks,
    freeze_blinded_tasks,
    load_annotation_rubric,
    validate_annotation_packet_binding,
)


def _unique_json_object(pairs: list[tuple[str, object]]) -> dict:
    value = {}
    for key, member in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON object member: {key}")
        value[key] = member
    return value


def _load_records(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".jsonl":
        values = [
            json.loads(line, object_pairs_hook=_unique_json_object)
            for line in text.splitlines() if line.strip()
        ]
    else:
        payload = json.loads(text, object_pairs_hook=_unique_json_object)
        values = payload if isinstance(payload, list) else payload.get("records", [])
    if not isinstance(values, list) or not all(isinstance(value, dict) for value in values):
        raise ValueError("annotation input must be a JSON array or JSONL objects")
    return values


def _assert_private(path: Path) -> None:
    try:
        path.resolve().relative_to(REPOSITORY_ROOT.resolve())
    except ValueError:
        return
    raise ValueError(
        "annotation tasks contain raw annotator-visible text and must stay outside "
        "the repository"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="private episode/artifact JSON or JSONL")
    parser.add_argument("--tasks", required=True, type=Path, help="private annotator task JSONL")
    parser.add_argument("--manifest", required=True, type=Path, help="private selection manifest")
    parser.add_argument("--rubric", type=Path)
    parser.add_argument(
        "--kind",
        choices=("primary_outcome", "requirement"),
        default="primary_outcome",
        help="primary outcome packets show artifact plus reference constraints",
    )
    parser.add_argument("--fraction", type=float, default=0.20)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    try:
        for path in (args.input, args.tasks, args.manifest):
            _assert_private(path)
        if args.tasks.resolve() == args.manifest.resolve():
            raise ValueError("task and selection outputs must have distinct paths")
        for path in (args.tasks, args.manifest):
            if path.exists() or path.is_symlink():
                raise ValueError("annotation output already exists; choose a new path")
        rubric = load_annotation_rubric(args.rubric)
        freezer = (
            freeze_blinded_outcome_tasks
            if args.kind == "primary_outcome"
            else freeze_blinded_tasks
        )
        tasks, selection = freezer(
            _load_records(args.input),
            fraction=args.fraction,
            seed=args.seed,
            rubric_version=str(rubric["rubric_version"]),
        )
        validate_annotation_packet_binding(tasks, selection)
        args.tasks.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        with args.tasks.open("x", encoding="utf-8") as task_output, args.manifest.open(
            "x", encoding="utf-8"
        ) as manifest_output:
            task_output.write(
                "".join(
                    json.dumps(task, ensure_ascii=False, sort_keys=True) + "\n"
                    for task in tasks
                )
            )
            manifest_output.write(
                json.dumps(selection, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
            )
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.exit(1, f"error: {error}\n")
    print(
        json.dumps(
            {
                "status": "prepared",
                "item_count": selection["item_count"],
                "duplicate_item_count": selection["duplicate_item_count"],
                "selection_sha256": selection["selection_sha256"],
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
