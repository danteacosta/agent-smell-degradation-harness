# Changelog

## Unreleased

### Added

- `skill_smells`: identifiability check, power and block-randomised schedule, paired statistics, triage of untrusted skills, and a reproducible re-analysis of the 51-pair follow-up. See `docs/skill-smells/`.

### Security

- CI actions are pinned to commit SHAs, tokens default to read-only, and checkouts do not persist credentials. The RealWorld author UI workflow keeps its tags because its bytes are part of a qualified instrument digest.
- `setuptools` 84.0.0 is replaced by 84.1.0 in the Linux lock (GHSA-xmj3-9gf7-h52w). The bundled protocol wheel gets a new hash because its metadata names the build tool version.

### Changed

- **Evaluation runner**: altered or missing traces now stop task evaluation or metric publication when they differ from emission receipts. Receipts provide local consistency checks, not independent custody or authenticated authorship.
- Tau2 policy analysis now keeps missing and technical outcomes unresolved, rejects duplicate trial slots, and schedules only unattempted confirmations after a valid initial failure. Empty eligibility is reported as not estimable.
- H2 project-bootstrap inference now fails closed whenever project-label support can produce a one-class resample, and the confirmatory gate verifies v3 precision-simulation accounting.
- Research documentation now records that the 220-intent/36-project H2 plan failed v3 diagnostic regeneration, distinguishes the unfrozen 288/36 central-scenario grid point from an approved confirmatory design, and identifies the remaining latent-score-to-ΔPR-AUC calibration gap.
- The prospective E2E pool now distinguishes 11 previously unexecuted obligations from the TodoMVC persistence bridge replication, which remains in the 216-position ceiling but no longer counts as new requirement diversity.
- The thesis boundary now separates the exploratory E2E target-failure contrast from the human ordinal-severity estimand in H1 and requires an explicit primary, co-primary, or construct-validation decision before confirmatory sizing.
- The obsolete 220-intent/36-project H2 artifact is now machine-labeled rejected after failing v3 regeneration, and the research roadmap records the current six-project E2E evidence boundary.

### Added

- **H2 reporting**: `construction_shortcut_control` in `eval/construction_shortcut.py` (outside the confirmatory freeze) reports direction-free AUROC for construction-only fields (order, identifier, arm markers) and flags label leakage through corpus construction; descriptive only and not part of the claim gate (motivated by arXiv 2608.22808, preprint). The literature matrix also records arXiv 2608.03222 as adjacent context.
- **H2 reporting**: `length_matched_control` in `eval/length_control.py` (outside the confirmatory freeze) reports length-only AUROC and length-matched score AUROC as a descriptive-only control for the trace-length confound (motivated by arXiv 2610.12375, preprint). It is not part of the claim gate, and the frozen protocol is unchanged.

- `eval.provider_manifest.configuration_identity_digest` and `identity_binding_gaps`: offline content-addressed run identity (model, instructions, tools, runtime) and a readiness check for live runs; legacy metadata is still accepted.
- Wedge reliability check CLI (`python -m wedge`) with `approve` / `warn` / `clarify` decisions and demo fixtures.
- Tier A/B provenance tagging in `ProvenanceRecorder`; `observability.features.extract_tier_a_features` excludes oracle labels.
- Mutation scoring for `test_gen` episodes (`eval/mutation.py`, `mutation_score` on episodes).
- RF-11 numerical inconsistency pair (10 vs 15 minute refund window).
- H2 group-split detector script (`python -m eval.h2_detection`).
- GitHub workflow `wedge-check.yml`, consumer guide `docs/wedge.md`, and `make wedge-check`.
- Wedge-first README positioning and design spec link.
