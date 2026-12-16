"""Offline cross-check of the pre-pilot plan's corpus declarations against the manifest.

``eval.prepilot_readiness`` accepts ``corpus.unique_intents``, ``all_sources_licensed``
and similar flags as self-declared values. This audit re-derives them from the
manifest file so a stale or optimistic declaration is visible. It never sets a
flag, approves a gate, calls a provider, or reads raw requirement text.

Findings are descriptive. In particular, ``llm_only_manipulation_review`` is a
warning, not a verdict: whether an LLM-only panel is acceptable before the
human 20% audit is a methodological decision for the advisor.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Mapping

SCHEMA_VERSION = "corpus-declaration-audit/v1"
_REQUIRED_RIGHTS = ("derivative_use_allowed", "external_provider_processing_allowed")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
# Advisory heuristic only (not a power calculation, not a gate): cluster-resampling
# inference is fragile with few clusters. Real power lives in scripts/confirmatory_power.py.
_FEW_PROJECTS_ADVISORY = 10
_MANIPULATION_FLAGS = (
    "clean_variant_realistic",
    "constraint_independently_auditable",
    "defect_present",
    "intent_preserved",
    "no_secondary_defect",
)


def audit_corpus_declarations(plan: Mapping[str, Any], manifest: Mapping[str, Any]) -> dict[str, Any]:
    discrepancies: list[str] = []
    warnings: list[str] = []
    if not isinstance(plan, Mapping):
        discrepancies.append("launch plan is not a JSON object")
        plan = {}
    if not isinstance(manifest, Mapping):
        discrepancies.append("corpus manifest is not a JSON object")
        manifest = {}
    corpus = plan.get("corpus")
    corpus = corpus if isinstance(corpus, Mapping) else {}
    records = manifest.get("records")
    records = [r for r in records if isinstance(r, Mapping)] if isinstance(records, list) else []

    intent_ids = [str(r.get("source_intent_id", "")).strip() for r in records]
    unique_intents = len({i for i in intent_ids if i})
    duplicated = sorted(i for i, n in Counter(intent_ids).items() if i and n > 1)
    if duplicated:
        discrepancies.append(f"duplicate source_intent_id values: {duplicated}")
    declared = corpus.get("unique_intents")
    if isinstance(declared, bool) or not isinstance(declared, int) or declared != unique_intents:
        discrepancies.append(
            f"plan declares unique_intents={declared!r} but manifest has {unique_intents}"
        )
    if manifest.get("record_count") != len(records):
        discrepancies.append("manifest record_count disagrees with its records")

    if corpus.get("all_project_ids_present") is True and any(
        not str(r.get("project_id", "")).strip() for r in records
    ):
        discrepancies.append("plan declares all_project_ids_present but a record lacks project_id")
    if corpus.get("all_sources_licensed") is True:
        for r in records:
            rights = r.get("rights_review") if isinstance(r.get("rights_review"), Mapping) else {}
            if not str(r.get("license", "")).strip() or not str(r.get("license_evidence_url", "")).strip():
                discrepancies.append(f"{r.get('source_intent_id')}: missing license or evidence URL")
            elif any(rights.get(k) is not True for k in _REQUIRED_RIGHTS):
                discrepancies.append(f"{r.get('source_intent_id')}: rights review does not allow derivative/provider use")
    if corpus.get("near_clone_screening_complete") is True and any(
        r.get("near_clone_reviewed") is not True for r in records
    ):
        discrepancies.append("plan declares near-clone screening complete but a record is unreviewed")
    if corpus.get("manipulation_checks_complete") is True:
        for r in records:
            check = r.get("manipulation_check") if isinstance(r.get("manipulation_check"), Mapping) else {}
            if any(check.get(k) is not True for k in _MANIPULATION_FLAGS):
                discrepancies.append(f"{r.get('source_intent_id')}: manipulation check incomplete or failed")

    reviewers = {
        str((r.get("manipulation_check") or {}).get("reviewer_id", ""))
        for r in records
        if isinstance(r.get("manipulation_check"), Mapping)
    }
    if reviewers and all(x.startswith("llm") or "panel" in x for x in reviewers):
        warnings.append(
            "llm_only_manipulation_review: every manipulation check is by an LLM panel "
            f"({sorted(reviewers)}); human audit and independence remain open decisions"
        )
        rated = [
            r for r in records
            if isinstance(r.get("manipulation_check"), Mapping)
            and r["manipulation_check"].get("clean_variant_realistic") is True
        ]
        if rated:
            warnings.append(
                "clean_variant_realism_llm_only: all "
                f"{len(rated)} clean_variant_realistic ratings come from an LLM panel; no practitioner "
                "realism rating exists (cf. Unterbusch et al., ICSE 2027): external-validity threat, "
                "whether a human realism audit is required is an open advisor decision"
            )
    # Pair integrity: a clean/defective pair whose hashes are missing, malformed or equal
    # carries no manipulation, so H1 would compare a requirement with itself.
    for r in records:
        rid = r.get("source_intent_id")
        clean = r.get("clean_requirement_sha256")
        defective = r.get("defective_requirement_sha256")
        if not (isinstance(clean, str) and _SHA256.match(clean) and isinstance(defective, str) and _SHA256.match(defective)):
            discrepancies.append(f"{rid}: clean/defective requirement hash missing or not a SHA-256 hex digest")
        elif clean == defective:
            discrepancies.append(f"{rid}: clean and defective requirement hashes are identical (no manipulation)")
    # Exact-duplicate leakage: one requirement text (by hash) appearing in two records, as
    # either side of a pair, is a duplicate unit that a project-level holdout cannot separate
    # and that counts one requirement twice in clustered inference.
    hash_owners: dict[str, set[str]] = {}
    for r in records:
        for key in ("clean_requirement_sha256", "defective_requirement_sha256"):
            h = r.get(key)
            if isinstance(h, str) and _SHA256.match(h):
                hash_owners.setdefault(h, set()).add(str(r.get("source_intent_id")))
    for h, owners in sorted(hash_owners.items()):
        if len(owners) > 1:
            discrepancies.append(
                f"requirement hash {h[:12]}... is shared by records {sorted(owners)}; exact duplicate across records"
            )
    # Leakage: a near-clone group that spans projects defeats a project-level holdout.
    group_projects: dict[str, set[str]] = {}
    for r in records:
        group = str(r.get("near_clone_group", "")).strip()
        if group and r.get("project_id"):
            group_projects.setdefault(group, set()).add(str(r["project_id"]))
    for group, members in sorted(group_projects.items()):
        if len(members) > 1:
            discrepancies.append(
                f"near_clone_group {group} spans projects {sorted(members)}; project-level holdout would leak"
            )
    projects = len({str(r.get("project_id", "")) for r in records if r.get("project_id")})
    if projects != manifest.get("project_count"):
        discrepancies.append("manifest project_count disagrees with records")
    per_project = Counter(str(r.get("project_id", "")) for r in records if r.get("project_id"))
    max_share = round(max(per_project.values()) / len(records), 4) if per_project and records else 0.0
    removed = [str(r.get("removed_constraint_id", "")).strip() for r in records]
    if any(not c for c in removed) or len(set(removed)) != len(removed):
        discrepancies.append("removed_constraint_id is missing or shared between records")
    if records and max_share > 0.5:
        warnings.append(
            f"project_concentration: one project holds {max_share:.0%} of records; "
            "project-level split and clustered bootstrap would be fragile"
        )
    if records and projects < _FEW_PROJECTS_ADVISORY:
        warnings.append(
            f"few_projects: only {projects} project cluster(s) (< {_FEW_PROJECTS_ADVISORY}, advisory "
            "heuristic); project-level holdout and clustered bootstrap intervals would be unstable, so "
            "any pre-pilot estimate is descriptive and not a basis for the confirmatory sample size"
        )
    families = {str(r.get("defect_family", "")).strip() for r in records} - {""}
    if records and len(families) == 1:
        warnings.append(
            f"single_defect_family: every record has defect_family={sorted(families)[0]!r}; "
            "H1 cannot be assessed across requirement-defect families from this corpus, and results "
            "must not be described as covering other smell classes"
        )
    if records:
        warnings.append(
            "single_constraint_load: each record removes exactly one constraint, so the corpus "
            "cannot probe constraint accumulation (cf. Constraint Decay, COLM 2026); a descriptive "
            "limitation, not a defect"
        )
    return {
        "schema_version": SCHEMA_VERSION,
        "claim_level": "non_confirmatory_pre_pilot",
        "consistent": not discrepancies,
        "discrepancies": discrepancies,
        "warnings": warnings,
        "derived": {
            "unique_intents": unique_intents,
            "projects": projects,
            "records": len(records),
            "max_project_share": max_share,
            "defect_family_counts": dict(sorted(Counter(str(r.get("defect_family", "")) for r in records).items())),
        },
        "approves_nothing": True,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plan", type=Path, default=Path("data/prepilot/launch-plan.candidate.json"))
    p.add_argument("--manifest", type=Path)
    a = p.parse_args(argv)
    plan = json.loads(a.plan.read_text(encoding="utf-8"))
    manifest_path = a.manifest or Path(plan["corpus"]["manifest_path"])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    report = audit_corpus_declarations(plan, manifest)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["consistent"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
