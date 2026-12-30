# Prospective temporal-warning analysis

Status: executable analyzer and prospective measurement specification; no
empirical early-warning benefit has yet been measured. This document is dated
by its Git commit and must be frozen before new confirmatory outcomes are seen.
Existing exploratory outcomes have already been inspected; any analysis of
them under this specification is retrospective and exploratory.

Compare three cumulative observation windows: T1, T1+T2, T1+T2+T3. Preserve B0
and B3 as defined by the thesis. These windows are extra ablations, not a
redefinition of B1 or B2. Use identical project splits, preprocessing, model
family, tuning budget and threshold-selection policy across windows. Fit on
training projects, choose thresholds on calibration projects only, and evaluate
the held-out projects once. Compare paired episode outputs, clustering
uncertainty by project; do not count replications as independent requirements.

Freeze an alert policy ID, its code/configuration hash and stage-specific
feature allowlists before collection. For an initial deterministic lineage
diagnostic, alert on a missing required, hash-bound obligation link observed at
the current stage. Absence of a checkpoint is missing data, not a semantic
omission. T2 adds planned coverage and T3 adds executed checks/lineage. To claim
provenance adds value beyond more information, also compare a content-only
version with the same stage content and budget but lineage fields removed.
Do not use terminal results to construct any alert or tune the threshold.

Optional comparator (not a redefinition of B0): a semantics-free, structure-only
trace monitor (for example a finite-state or directly-follows model over tool/step
activity, as in [Automata v2](https://arxiv.org/html/2608.23670v2), listed at NeurIPS 2026; the original v1 assessment remains historical)
may be run as an extra operational ablation with the same project-level split,
calibration-only thresholds and stage allowlists. It is fitted on training projects
only; the cited work splits by trace, which risks shared-project regularities
here. Whether it is preregistered is a human decision; see
`literature-matrix.md` (2026-10-02).

`python -m eval.temporal_diagnostics --episodes PRIVATE.jsonl --output PRIVATE-report.json`
consumes one row per episode with:

- episode_id and intent_id for identity and clustering;
- terminal_ms, measured from the same monotonic origin as stage timestamps;
- terminal_defect: true, false or null, joined only after all alerts are frozen;
- stages: stage (T1/T2/T3), available_ms, alert (boolean), and incremental
  cost_microusd (integer or null). Missing stages are omitted, not fabricated.

Keep an accompanying manifest with source hashes, alert policy hash, stage
allowlists and outcome provenance (construction oracle, machine label or blinded
human label). The analyzer computes no alerts itself and cannot certify the
provenance of caller-supplied observations. It rejects duplicate episodes,
duplicate stages, nonmonotonic times and any observation at or after T4.

Report per window:

- planned, complete and missing-stage episode counts;
- alerts and outcome-labeled denominators;
- false alerts divided by independently nondefective labeled episodes, and
  the same rate per 100 eligible episodes;
- first observed alert stage, warning coverage and lead time to T4;
- cumulative observation cost, available-cost subtotal and missing-cost count;
- schema/transport failures, abstentions and missing checkpoints separately.

The first observed alert is not proven to be the earliest possible alert when
an earlier checkpoint is missing. A null lead time means no observed alert;
zero cost is valid only when measured (for example a local deterministic T3).
Report latency and instrumentation overhead separately from total generation
cost; extra delay caused by instrumentation needs an uninstrumented matched
comparison. Unlabeled episodes cannot supply false-alert or detection rates.

## Missing-stage sensitivity, not calibrated uncertainty

`temporal-diagnostics/v2` preserves the original complete-stage `false_alert_rate`
and labels its scope explicitly. In addition, `missing_stage_bounds` keeps every
supplied terminal-labeled episode, including those with missing checkpoints.
For each outcome group, let N be the supplied-label count, A the episodes with
an observed alert in the window, and U the incomplete episodes with no observed
alert. The possible alert-rate range is [A/N, (A+U)/N]. An observed alert makes
the OR policy true even if another checkpoint is missing. With N=0 the bounds
are null. Unknown terminal labels are counted separately and never imputed.

For nondefective labels this is a missing-stage false-alert range; for defective
labels it is a detection range. These are deterministic completion bounds, NOT
confidence intervals, conformal prediction intervals, population estimates or
proof that machine labels are correct. They cover only supplied rows; execution-plan reconciliation below reports
entirely missing episodes separately without assigning labels.
Changing the alert policy requires a new derivation. No project-level inference
is performed here, and no new model training or H2 feature is introduced.

Example: one completely observed, nondefective no-alert episode and one
nondefective episode missing T2/T3 produce a complete-case false-alert rate of
0, but a possible rate from 0 to 0.5. Showing only the former conceals a real
observability limitation. This is an arithmetic fixture, not an empirical result.

The known-cost subtotal now retains every measured stage cost, even in partially
observed episodes or beside an unknown cost. The total remains null whenever a
required stage or cost is unknown. `missing_cost_episodes` counts episodes with
an observed stage whose cost is null; absent stages are counted separately.
`first_alert_prefix_complete` distinguishes a fully observed prefix from an
alert whose earlier checkpoints are missing; null means no observed alert.
V1 reports remain historical and must not be silently rewritten as v2.

[Sheng et al., EMNLP 2025](https://doi.org/10.18653/v1/2025.emnlp-main.569)
study calibrated judge intervals, which require reference labels and
exchangeability. We therefore defer conformal claims until an appropriate
independent calibration set exists. Our completion bounds are separate local
bookkeeping, not an implementation or replication of their method.

Historical empirical limitation: the original 72-call control run found poor deletion
sensitivity. Historical machine-clean labels cannot supply a trustworthy
false-alert denominator. Collection of new temporal/lineage observations and
valid terminal outcomes remains necessary before claiming early-warning value.


## Prefix access contract and supplementary comparator (2026-10-02)

The primary fixed B0/B3 model definitions and existing F1 threshold policy remain
unchanged. The following structural comparator and recall-at-FPR operating point
are supplementary candidates pending a prospective freeze, not new primary claims.
Full-trace classification (Automata's SWE-agent AUROC 0.799), prefix ranking
(rank-AUROC 0.66 near 25%) and simulated stopping are different evaluations.
CodeTracer's backward localization is post-outcome; its diagnosis inputs are not
admissible early-warning inputs. Diagnosis costs must be included in total cost.

| Detector | T0 input | Available T1–T3 prefix | Never accessible |
| --- | --- | --- | --- |
| B0 | Submitted requirement and frozen static features | Operational features available by the same cutoff | Provenance family, T4, oracle outputs, terminal labels, clean counterpart, removed-clause identity |
| B3 | Same submitted requirement/static input | B0 plus cumulative constraint provenance through the current stage; primary B3 uses T1–T3 | T4, oracle outputs, terminal labels, clean counterpart, removed-clause identity |
| S-structure (supplementary) | No requirement text | Registered activity types, order and monotonic availability timestamps; derived counts/transitions/repetition | Text/diffs, semantic payloads, constraint IDs, labels, total/future trace length, T4 |
| Content-only (supplementary) | Same static input | Same permitted stage content and budget as the provenance comparison with lineage links removed | Terminal information and privileged counterpart/label data |

No detector receives the arm name, project ID, run ID or replication ID as a
predictor. IDs join records and define splits only. A missing checkpoint is an
abstention/missing observation, not a missing requirement condition. Online
cutoffs use absolute elapsed time and stage completion, never a percentage of
future total trace length. Fit preprocessing, activity vocabulary and structural
models on training projects only. Choose thresholds on calibration only. Freeze
alerts, feature hashes and cutoff receipts before the label-plane join.

`eval.temporal_comparator.structural_features` is a bounded supplementary adapter
for already isolated prefix events. It admits only stage/time/registered activity;
rejects extra fields, future stages, future times and free-text activities; and
preserves ordered transition counts. It is not an implementation of the paper's
FSM and does not replace the hash-bound feature extractor. Before a real run,
qualify the runtime event-normalization mapping and bind its code/config hashes.
The staged runtime's small activity alphabet may offer little signal: this is a
measured limitation to report, not a reason to add semantic text to S-structure.

`fit_fpr_threshold` supplies a supplementary calibration-only operating point:
maximize recall under a prospectively specified empirical FPR budget. Equal recall
prefers the larger threshold; no useful feasible threshold returns null (abstain).
The candidate budget is 0.05, pending approval; it is not a guaranteed test FPR.
Report calibration negative counts and attained FPR/recall on test. Do not silently
replace the frozen primary F1 policy or select the budget after seeing outcomes.

## Next temporal cohort: candidate preparation and gates

The [candidate register](../../data/prepilot/temporal-warning-plan.candidate.json)
reuses the existing pre-pilot launch gate, but does not promote its old corpus to
unseen data. Proposed scale: 12 NEW independently reviewed intents from six
projects, clean/defective pairs, two distinct qualified providers, three runs per
variant/provider: 144 planned episodes if all gates pass. This is an engineering
and estimation pilot, not a sufficiently powered confirmatory H2 sample. Source
selection remains unfrozen: the proposed source pairs below are drafts, not admitted cases or fabricated approvals.

Use the existing pinned sources as a search pool, not as admitted cases. Review
prior run registries, near clones and exposure logs before assigning fresh IDs.
Select on source eligibility and auditable constraints before observing generated
outcomes; retain null cases and failed admissions. Record source/revision/license,
constraint IDs, A/B-equivalence where a rewrite is used, single-condition deletion,
reviewer identity and prior exposure. This temporal candidate retains its original
human-review admission fields. The user-approved exploratory screening workflow
uses two LLM judges plus a third adjudicator (`scripts/run_llm_screening.sh`).
Machine decisions may support exploratory selection, but must not be entered as
human reviews or confirmatory approvals. The screening amendment retains a 20%
human audit before confirmatory claims. A `no_go` from this temporal candidate
applies only to its unfrozen collection, not to all exploratory collection. Never
expose the complete counterpart or rubric to the generator.

Assign all intents/variants/repeats and near-clone-connected projects together with
`eval.splits`. Candidate allocation is 3 training / 1 calibration / 2 test projects;
the exact identities and seed require freeze before generation. One calibration
project and two test projects cannot support robust population inference; enlarge
for confirmation using the existing precision/sample gates. If either calibration
or test is one-class, affected metrics are undefined/blocked, not zero.

Collection uses the existing runtime-native staged producer with separate bounded
T1 interpretation, T2 plan, T3 externally materialized execution evidence and T4
acceptance criteria. Validate substantive checkpoints, identities, monotonic times,
request/configuration hashes, cost and stage receipts. Do not reconstruct timestamps
from final output or call retrospective E2E reports temporal trajectories. Qualify
two real configurations, the event adapter and private custody before collection.
Browser E2Es can qualify engineering controls; they do not replace blinded ordinal
acceptance-criteria labels, annotation agreement or the primary label manifest.

After alerts are sealed, independently double-annotate T4 under the f…392 tokens truncated…e recorded span. A proposed constraint ID and a testable obligation
are recorded per pair. These are assistant-prepared materials, not reviewed
scientific labels. The selection and project partition remain unfrozen.

| Project | Candidate comparison | Removed condition |
| --- | --- | --- |
| StrictDoc | SDOC-SRS-151 / SDOC-SRS-110 | Default presentation view / document classification |
| CASS | SRCH-002 / SRCH-006 | Maximum search size / exclusion of unreadable objects |
| TodoMVC | Counter / Clear completed | Exact pluralization examples / hide button when no completed todos remain |
| RealWorld | Feed Articles / Unfollow user | Newest-first ordering / no extra parameters |
| Kanboard | Cross-project duplication, two omissions | Destination membership restriction / destination assignee |
| Paperless-ngx | Public share links, two omissions | Expired/deleted link redirect / access without login |

The bounded audit checks prior recorded input strings, not titles or outcomes.
Its hashed inventory contains 898 JSON/JSONL files. It found no complete-clean
input match after whitespace normalization. Paraphrases, overlapping clauses,
previous private experiments, source familiarity and pretraining remain
unresolved. In particular, TodoMVC retains “pluralized form” and an example;
CASS retains “KBAC access control”. These cues may let a model reconstruct the
removed condition. The independent manipulation review must decide whether
each omission is suitable. Reject or revise candidates **before** generation,
not after seeing which ones cause failures. Sibling omissions sharing an
excerpt are related observations; keep them in the same project partition.
This two-arm engineering pilot has no rewrite-control and cannot disentangle
all length/phrasing effects. It does not amend the confirmatory corpus.

Reproduce the source checks with:

```sh
python -m eval.temporal_cohort_candidate \
  --candidate data/prepilot/temporal-warning-source-drafts.json \
  --output /tmp/temporal-warning-exposure-audit.json
```

`runtime_prefix_features` now accepts typed runtime-native checkpoint
observations and maps interpretation → T1, plan → T2, execution/tool → T3.
It reads registered activity names and observation times only, without
traversing semantic payloads. Already isolated prefixes are required; future,
reconstructed and ambiguous-clock observations fail closed. Production clock
behavior and the actual collector adapter still require qualification.

The supplementary comparison runner accepts a prediction table and a
**separate** outcome table. Predictions carry episode/project/intent/run/
replication identities for joining and grouping, not as detector features.
Each prediction has ordered T1–T3 observations with availability times and
scores from B0, B3 and S-structure. Each outcome has episode ID, the predeclared target constraint ID, a resolved
binary terminal label and terminal time. Prediction/outcome constraint IDs must
match. This supplementary comparison analyzes one target per episode; it does
not replace the primary per-constraint analysis or non-target diagnostics. Incomplete or mismatched cohorts,
project overlap (including case/whitespace aliases), cross-project related
intents and observations at/after T4 fail closed. Unresolved labels require
resolution or an explicitly preregistered missing-label analysis; do not
silently discard them to make the runner pass.

```sh
python -m eval.temporal_comparison_report \
  --predictions /private/sealed-prefix-scores.json \
  --outcomes /private/independent-outcomes.json \
  --max-fpr 0.05 --output /private/temporal-comparison.json
```

The supplementary threshold is fitted to the **maximum prefix score per
calibration episode**, implementing the policy “alert in any T1–T3 prefix”.
This requires a comparable score scale across prefixes for each detector,
fixed before calibration. Three independently budgeted checkpoint thresholds
would not constrain the episode false-alarm rate. The output includes stage
average precision, episode maximum-score average precision, test recall/FPR,
first-alert stage, lead time separately identified for true/false positives,
and B3-minus-B0 / B3-minus-S-structure deltas using the existing project
bootstrap gates. The proposed two-test-project pilot remains descriptive.
An empirical calibration bound is not a guarantee of held-out FPR.

The runner does not train detectors or prove that supplied scores were sealed
before T4. Freeze train-only models, score scaling, project/clone groups,
input hashes, schedule and calibration policy separately. Verify the complete
scheduled cohort and independent annotation lineage before running it.
Score-file hashes in the report support custody, not proof of blinding or
causal validity. Primary H2 B0/B3 definitions and the existing F1 threshold
policy are unchanged. No provider-backed episodes were collected for this
preparation, and no synthetic test fixture is experimental evidence.

### Readiness audit: keep the 120- and 144-episode plans separate

The historical `eval.prepilot_readiness` gate is intentionally fixed to its
120-episode design. It cannot admit this proposed 144-episode cohort. The
candidate now references `eval.temporal_warning_readiness` for an offline
readiness audit and preserves the old launch-plan path as historical context.
The new check verifies the cohort/source/audit hashes, declared design,
selection and project partition, source-bound review metadata, two distinct
runtime-native provider identities, annotation/blinding, prefix clocks,
feature/score policy, schedule and finite cost envelope. It does not modify
the historical gate or authorize provider execution.

```sh
python -m eval.temporal_warning_readiness \
  --plan data/prepilot/temporal-warning-plan.candidate.json \
  --output /private/temporal-warning-readiness.json
```

A blocked candidate returns exit code 2 while preserving the report. Even
when all prerequisites are declared, the result is `prerequisites_declared`,
not scientific validation or launch authority. Review metadata and hashed
qualification references in this candidate require independent authenticity checks;
this declarative check cannot prove independence or competence.

For this candidate, freeze the feature definitions and comparable score policy
before training collection. Fit detector weights only on the training
partition after independent training labels become available; then seal those
weights before calibration/test scoring. Freeze thresholds on calibration
only. Do not require fitted weights before collecting the data needed to fit
them, and do not fit on held-out outcomes to fill that gap.

Before releasing review packets, freeze the ordered candidate IDs and preserve
the packet's `candidate_inventory_sha256` in an external decision record. A
matching digest detects inventory replacement; it does not admit candidates or
validate their semantics, rights, independence, labels or representativeness.

## Proposed manipulation-admission check: dependent omissions (2026-10-20)

For the next prospective source review, record for each candidate deletion:

1. The exact removed span and target `constraint_id`.
2. Whether another clause depends on that span, becomes dangling, or changes scope.
3. Whether retaining the rest leaves a plausible specification and preserves all
   non-target obligations; record surviving cues separately from dependencies.
4. Independent reviewers' judgments and an adjudicated admission/exclusion reason.

If a realistic deletion requires removing another independently testable
obligation, do not admit it as a single-condition intervention. Retain it in
the candidate/exclusion log or propose a separately designed compound treatment.
Do not rewrite the remaining text merely to rescue the candidate, or use generated
failures to decide admission. An exact byte-span deletion check cannot certify
these semantic properties.

Rationale: [Arora et al. (EMSE 2019)](https://doi.org/10.1007/s10664-019-09693-x)
explicitly model dependencies among removable segments. Our checklist is a
prospective design proposal, not their detector or a retrospective label change.
The matrix records the evidence limits. Approval is still required before adding
fields to a frozen rubric; B0/B3, H1/H2 and existing candidate materials remain
unchanged. A conceptual-domain-coverage comparator would require its own design
and information-access audit, not automatic admission as a baseline.

`eval/manipulation_admission.py` now prepares this review gate for human
adjudication. It requires exact coverage of a separately frozen candidate
inventory, at least two distinct reviewers per candidate, explicit dependency
and non-target-preservation judgments, and rejects outcome/treatment fields.
The v1 packet accepts only the declared typed review fields; unknown metadata
and alternate outcome-field spellings are rejected rather than copied through.
This structural check cannot establish that free-text evidence is outcome-blind
or that distinct reviewer identifiers represent independent people.
It does not admit candidates automatically and always marks the packet as
non-confirmatory until human adjudication and rubric approval.
The packet also reports agreement separately for removed span, target
`constraint_id`, dependency set, non-target preservation, remainder plausibility
and recommendation. Any disagreement or blocking judgment sets
`requires_adjudication`; reviewer disagreement is retained rather than collapsed.


## Concrete source-draft handoff — 2026-10-27

This is an engineering review queue, not a selected or admitted confirmatory
corpus. The existing public file
[`temporal-warning-source-drafts.json`](../../data/prepilot/temporal-warning-source-drafts.json)
was audited at repository revision `66712467cd093b412d4787c80fed428c00ae3d60`.
The existing `validate_candidate` implementation verified **12 source-span
deletion pairs across six projects**, including source/license file hashes,
source excerpt offsets, exact deletion reconstruction and target identity.
It does not establish source rights, semantic validity, reviewer independence,
lack of contamination, or confirmatory eligibility.

Canonical JSON content digest (UTF-8, sorted object keys, compact separators,
Unicode unescaped):
`2ec1b291c24cffe61bf6fad1c99ffa6a4013de6f679ca82d9de1004e3e60016b`.

Ordered candidate-ID digest (the admission-packet convention):
`fbcce00ccb12dc3d8591a45309601de3bdd9d25c664de08be7ef3ec5b228bb92`.

These are snapshot identifiers, **not an externally attested pre-review freeze**.
The full-content digest and the ID-list digest bind different objects. Preserve
both, together with the exact source revision and rubric, in the eventual
external decision record; do not replace a content commitment with an ID hash.

| Candidate ID | Project | Source locator | Proposed target ID |
| --- | --- | --- | --- |
| `prospective-sdoc-srs-151` | strictdoc | SDOC-SRS-151 STATEMENT | `prospective-sdoc-srs-151-c01` |
| `prospective-sdoc-srs-110` | strictdoc | SDOC-SRS-110 STATEMENT | `prospective-sdoc-srs-110-c01` |
| `prospective-cass-srch-002` | CASS | SRCH-002 requirement table text column | `prospective-cass-srch-002-c01` |
| `prospective-cass-srch-006` | CASS | SRCH-006 requirement table text column | `prospective-cass-srch-006-c01` |
| `prospective-todomvc-counter` | todomvc | ### Counter | `prospective-todomvc-counter-c01` |
| `prospective-todomvc-clear-completed-button` | todomvc | ### Clear completed button | `prospective-todomvc-clear-completed-button-c01` |
| `prospective-realworld-feed-articles` | realworld | ### Feed Articles | `prospective-realworld-feed-articles-c01` |
| `prospective-realworld-unfollow-user` | realworld | ### Unfollow user | `prospective-realworld-unfollow-user-c01` |
| `prospective-kanboard-destination-membership` | kanboard | Duplicate a task to another project | `prospective-kanboard-destination-membership-c01` |
| `prospective-kanboard-destination-assignee` | kanboard | Duplicate a task to another project | `prospective-kanboard-destination-assignee-c01` |
| `prospective-paperless-share-expiry` | paperless-ngx | Share Links | `prospective-paperless-share-expiry-c01` |
| `prospective-paperless-share-no-login` | paperless-ngx | Share Links | `prospective-paperless-share-no-login-c01` |

There are **10 distinct source-excerpt groups**, not 12 independent excerpts:
the Kanboard destination-membership/destination-assignee pair shares one source
span, and the Paperless share-expiry/share-no-login pair shares another.
All candidate siblings remain in their project's partition. Different excerpts
also do not establish independent semantic obligations or source families.
No item is excluded here based on generated behavior.

**Next executable human handoff.** Before any new outcomes, the custodian
approves selection, rights and the rubric; records the above commitments
externally; assigns two genuinely independent reviewers; and gives both the
same pinned source/variant materials without generated outputs or model
identities. Each reviewer supplies the fields required by
`prepare_manipulation_admission`. Adjudicate dependency, source-faithfulness
and non-target-preservation disagreements; retain every exclusion and reason.
Current state remains `selection_frozen=false`, `human_approvals=0`,
`confirmatory_eligible=false`.

A single deletion can be syntactically valid without being an atomic or useful
intervention. Related mutations can distort assessment when counted repeatedly
([Papadakis et al., ISSTA 2016](https://discovery.ucl.ac.uk/1508136/1/ISSTA16.pdf)).
This is an analogy motivating explicit grouping, not proof that these omission
pairs subsume one another. Do not use future kill vectors or terminal labels to
select a more favorable confirmatory set; any outcome-based subsumption analysis
must be a separately labelled exploratory sensitivity analysis.


## Unfilled review forms — 2026-10-28

The [authoring template](../../data/prepilot/temporal-warning-manipulation-review-template.json)
contains two separate 12-row review slots for the existing candidate snapshot.
It is a preparation artifact with **24 unfilled forms**, not 24 observations,
human annotations, or approvals. Each row contains only the admission API's
declared review fields; only candidate IDs are filled. All judgments and actual
reviewer identities remain null, so the admission API rejects the untouched file.

The custodian must give each reviewer only their own `reviews` list, the
same pinned source materials and the approved rubric. Keep responses separate
until both are complete. Slots A/B are routing labels, not reviewer identities.
Do not show generated outputs, provider identities or the other reviewer's
judgments. Verify content and ID commitments before distribution; a manifest
does not prove external custody or independent people.

After independent completion, combine both review lists and call
`prepare_manipulation_admission(reviews, expected_candidate_ids=...)`.
Record disagreement before adjudication and preserve original answers.
Do not replace null judgments with defaults to make validation pass.
Calibration examples and guideline revisions must be separate from scored
candidate judgments; approve the rubric before assigning the scored review.

[Paiva et al., Requirements Engineering 2026](https://doi.org/10.1007/s00766-026-00462-z)
provide a relevant caution: human-mean correlation is not the same as adequate
inter-rater agreement. Their linguistic-quality task is different from our
semantic manipulation-admission task, so neither their agreement values nor a
sample percentage is a transferable admission threshold.


## Isolated assignment export — 2026-10-30

The offline exporter avoids manually editing the combined authoring template.
From the repository root, prepare one assignment at a time:

```sh
python -m eval.manipulation_review_handoff \
  --template data/prepilot/temporal-warning-manipulation-review-template.json \
  --candidates data/prepilot/temporal-warning-source-drafts.json \
  --slot reviewer_A --output /PRIVATE/reviewer-A.json
```

Repeat with `reviewer_B` and a different private output path. The exporter checks
the full candidate-content digest, ordered inventory, both slots' coverage,
declared review fields and null judgments before exporting only the requested
slot. It rejects completed forms and extra fields in either slot, and refuses
to overwrite an existing file. It neither copies peer responses nor generates
human judgments. The packet includes content and inventory commitments; these
are not externally attested freezes.

The custodian must separately supply the same pinned sources and approved
rubric, verify rights and actual reviewer independence, and record distribution
and later adjudication privately. No email is sent and no provider is called.
Completed responses and identifiable staffing records must stay outside Git.

For each human-review task, retain recruitment/expertise, relevant language
proficiency, training/calibration, workload, compensation arrangements, rubric
version, independent pre-adjudication judgments and disagreement resolution.
Document unavailable information explicitly rather than infer it from filled
forms. [Kunilovskaya et al., EMNLP 2026](https://aclanthology.org/2026.emnlp-main.396/)
motivate task-level reporting; their reporting audit does not validate our labels
or supply an agreement/admission threshold.


## Temporal outcome accounting — 2026-10-31

The offline `temporal-diagnostics/v2` report now explicitly declares
`positive_class=terminal_defect=true`. At each cumulative horizon it reports
`defective_labeled_episodes`, `true_alerts`, `missed_defects`,
`nondefective_labeled_episodes`, `false_alerts` and
`nondefective_without_alert`. Recall is true alerts divided by complete-stage,
defective labeled episodes; false-alert rate uses complete-stage, nondefective
labeled episodes. An empty denominator yields null, never zero. The existing
`rate_scope` and missing-stage bounds remain mandatory context.

Episode diagnostics retain the supplied terminal label and classify the first
observed alert as true, false or unlabeled; no observed alert is reported
separately and does not imply a complete negative prefix. Lead time remains an
observed interval, with `first_alert_prefix_complete` retained. Do not pool
false-alert lead times into true-warning antecedence.

These outputs carry `output_plane=label_joined_diagnostics_not_features`.
Labels are joined only after alert freezing; none of these joined fields may
enter a T1–T3 predictor. The analyzer does not authenticate the supplied labels,
fit H2, generate PR-AUC/calibration, or perform project-clustered inference.
Aggregate rates are descriptive episode counts, not independent-project estimates.

[Jin and Chen](https://doi.org/10.1007/s10515-026-00638-5) motivate two-sided
error reporting; their positive class is correct code, the opposite of the
defect-positive convention here. Their percentages and error names are not
transferred. Six offline regressions protect polarity, both denominators,
missing/unlabeled cases, observed lead-time classes and input immutability.


## Execution-plan reconciliation — 2026-11-01

An episode that produces no diagnostic row must not disappear from execution
accounting. Supply the ordered JSON array of episode IDs derived from the
separately frozen execution plan:

```sh
python -m eval.temporal_diagnostics --episodes PRIVATE.jsonl \
  --expected-episode-ids PRIVATE-planned-ids.json --output PRIVATE-report.json
```

The analyzer rejects duplicate/noncanonical planned IDs and observed IDs outside
the plan. At each horizon, `planned_episodes` counts the supplied plan,
`supplied_episodes` counts received rows, `missing_stage_episodes` counts partial
rows and `missing_entire_episodes` counts planned IDs with no row at all.
Complete-stage + partial-stage + entirely absent counts equal the planned count.
`cohort_reconciliation` retains missing IDs in plan order and an ordered-list
SHA-256 commitment. It does not authenticate or externally freeze that plan;
the custodian must verify it against the approved run/replication ledger.

No synthetic row, label, alert, timestamp or cost is generated for an absent
episode. Total cost stays null when any planned episode is absent, while measured
subtotals remain visible. Recall, false-alert rate and missing-stage bounds keep
their existing supplied-label/complete-stage scopes; absence is not a negative
label. Without a plan, coverage remains explicitly `supplied_rows_only`,
and missing IDs/counts are null rather than an asserted zero.

[WebStep](https://arxiv.org/pdf/2606.15673) provides adjacent process-evaluation
context, not evidence for H1/H2. Its task-oracle semantic states and post-hoc
bifurcations must not enter deployable T1–T3 features. Its safe-pass convention
can count an unissued final commit as terminal success (Appendix C.3); do not
transfer that convention to our target-obligation labels. The reconciliation
change follows the explicit missing-row counterexample, not an effect estimate
or threshold imported from WebStep. Seven new offline tests cover the plan and
CLI boundary; no provider execution or confirmatory eligibility is authorized.


## Source materials in isolated assignments — 2026-11-02

Use `--include-materials` with the existing assignment exporter to attach a
strict projection of the bound candidate snapshot: candidate/project IDs,
source/license/notice locators and hashes, the reference excerpt and proposed
remainder. Default exports remain form-only. Each reviewer receives the same
materials with only their own blank forms.

The projection excludes proposed target answers, candidate smell classifications,
exposure metadata, review status, generated outputs and peer judgments. Nested
payloads in source locator fields are rejected. The full candidate-content
commitment still binds the source snapshot, and returned objects do not alias
the input. Without `--source-root`, the packet declares proposals, `source_files_reverified=false`
and `confirmatory_eligible=false`; it does not re-open source/license bytes or
approve rights. Before distribution, the custodian must independently verify
the pinned files, surrounding context, notices, rights and rubric.

[BenchGuard](https://arxiv.org/pdf/2604.24955) motivates inspecting coupled
artifacts rather than treating a reference implementation as unquestioned truth.
Every oracle obligation must be supported by authoritative project material;
reference-code behavior alone is insufficient. Its execution-informed audit
may inspect outcomes, so that mode must remain separate from blinded prospective
manipulation admission. We implement no automated semantic reviewer and import
no confidence threshold, scientific label or model-based approval.

## Offline source-file verification before review — 2026-11-03

The custodian can now re-open the pinned local files before exporting either
assignment:

```sh
python -m eval.manipulation_review_handoff \
  --template data/prepilot/temporal-warning-manipulation-review-template.json \
  --candidates data/prepilot/temporal-warning-source-drafts.json \
  --slot reviewer_A --include-materials --source-root . \
  --output PRIVATE-assignment-A.json
```

`--source-root` requires material export. Verification checks source and license
SHA-256 values, any declared NOTICE path/hash pair, source excerpt bounds and
text, the declared single deletion and target constraint identity. Resolved paths,
including symlinks, must stay inside the supplied root. Missing files, drift or
invalid metadata fail before output creation. Existing responses remain protected
by exclusive creation. Target answers are checked internally and remain excluded
from reviewer materials. The default form-only/unverified modes are unchanged.

A passing packet sets `source_files_reverified=true` with a bounded scope;
`confirmatory_eligible` stays false and every human judgment remains null.
This verifies the supplied local snapshot, not its upstream authenticity,
completeness of notices, reuse rights, pretraining novelty or semantic validity.
An attacker changing both bytes and expected hashes is outside this check;
independent custody and comparison with the authoritative revision remain required.

Validation on 2026-11-03: 18 offline unittest cases passed, including eight new
verification cases. Both isolated assignments verified all 12 existing proposed
pairs across six projects against freshly retrieved pinned source/license/NOTICE
files. These are preparation checks, not reviewed corpus entries or H1/H2 evidence.

[Cleland-Huang and Vierhauser (Requirements Engineering, 2026)](https://doi.org/10.1007/s00766-026-00479-4)
provide dataset-lineage context, not H1/H2 evidence. Hash matching cannot
establish non-exposure. Existing project holdouts and independent exposure
controls remain required; no classification baseline or perturbation protocol
is adopted.

## Pre-adjudication agreement diagnostics — 2026-11-04

Before adjudication, retain the original independent responses. The optional
offline reporter consumes those responses and the separately approved review
inventory; it never fills missing reviews or supplies an admission decision:

```sh
python -m eval.manipulation_review_agreement \
  --reviews PRIVATE-independent-reviews.json \
  --expected-candidate-ids PRIVATE-approved-review-ids.json \
  --output PRIVATE-pre-adjudication-agreement.json
```

The existing admission validator rejects incomplete coverage, duplicate/aliased
candidate-reviewer identities, malformed judgments and extra/outcome fields.
The reporter additionally requires exactly the same two recorded reviewer
identities across every candidate. It does not silently select complete cases
from a changing reviewer pool. It binds the ordered inventory digest, not
independent custody or the candidate/rubric content; these remain external gates.

For every checklist field it reports agreeing candidates, the full candidate
denominator and raw agreement. Dependency lists are compared as sets while
the input responses remain untouched. For the nominal decisions
`admit`, `exclude`, `uncertain`, it reports a 3-by-3 table with explicit reviewer
orientation, row/column marginals, observed agreement and the marginal-based
expected agreement. Unweighted Cohen's kappa is `(Po - Pe) / (1 - Pe)`;
when `Pe=1`, kappa is null with `degenerate_marginals`, even if raw agreement
is perfect. Category imbalance and small samples must be interpreted with the
table, not hidden by a single coefficient.

These are descriptive pre-adjudication diagnostics, not project-clustered
confidence intervals, population estimates, a reliability threshold or validity
evidence. The reporter cannot authenticate human status, blinding, independence,
rights or whether the supplied responses preceded adjudication. Metric choice,
adequacy criteria, calibration rounds and the rubric still require human
approval before confirmatory use. Original private responses and adjudication
history must be retained separately; exclusive output creation prevents overwriting.
Blank authoring templates cannot produce an agreement report. No real review
scores are reported because the independent reviews remain pending.

[Baltes et al., EMSE, online 2026-11-03](https://doi.org/10.1007/s10664-026-10922-3)
provide reporting guidance: agreement alone is not validity. Their illustrative
thresholds are not adopted here. Their recommendation for an open-model baseline
also requires an explicit design decision or justified limitation; no model,
provider runtime or budget is added by this change.

Validation: seven new synthetic pytest cases plus 39 existing admission cases
passed. The hand-computed table yields `Po=3/4`, `Pe=5/16`, `kappa=7/11`;
other tests cover negative kappa, degenerate consensus, reviewer/coverage drift,
field-level disagreement, input immutability, CLI rejection and no overwrite.

## Bind agreement diagnostics to the original responses — 2026-11-05

The reporter now includes `review_content_sha256`, in addition to the ordered
candidate-inventory digest. Previously, two batches with identical decisions
and agreement counts but different written reasons produced identical reports.
The new commitment binds every validated review field, including reasons,
removed spans, original reviewer identifiers and dependency lists, without
copying private responses into the aggregate report.

Canonicalization is explicit: use the supplied candidate-inventory order, then
sort each candidate's reviews by NFKC/casefold reviewer identity; retain original
field values and list order; serialize with sorted object keys,
`ensure_ascii=False`, compact comma/colon separators and UTF-8; hash with SHA-256.
Input row order and JSON object-key order do not affect the digest. Changes to
original text, identity spelling or dependency-list ordering do affect it, even
where aggregate statistics are unchanged. This is not a raw-file checksum.

The custodian must retain the original private responses and recompute this
digest when checking which batch a report describes. The digest cannot establish
authorship, collection time, independence or pre-adjudication custody, nor bind
the rubric or candidate-source content. Those commitments remain separate gates.
Do not publish hashes of private judgments without considering linkage and
guessability; this report belongs with the private review evidence. No review
score, scientific label or approval is supplied by this change.

[Curto et al., EMSE, online 2026-11-03](https://doi.org/10.1007/s10664-026-10981-6)
offer adjacent evidence about prevalence-sensitive agreement. Their binary
elicitation judgments differ from our nominal manipulation decisions. A new
synthetic regression checks that raw agreement of 0.80 can coexist with
`Pe=0.82` and negative kappa; it reproduces no published observations. No AC1,
binary recoding, cutoff or similarity-based correctness label is adopted.

Validation on 2026-11-05: 49 targeted pytest cases passed, including three new
cases for prevalence, changed reasons and canonical content binding. The CLI
round-trip test also checks that the written digest matches the input responses.
Original review objects remain untouched and confirmatory eligibility remains false.





## Reject ambiguous review JSON before hashing — 2026-11-06

The agreement CLI rejects repeated JSON object member names before schema validation
or digest computation, including names that become identical after JSON escape
decoding. For example, two `decision` members must not be reduced to the last
value and then treated as an unambiguous review snapshot. This is a local input
rule informed by [RFC 8259, Section 4](https://www.rfc-editor.org/rfc/rfc8259#section-4).
The Python API accepts already-decoded objects and cannot detect keys discarded
by a caller's parser. Keep original private exports and use the strict CLI for
file intake. No review, rubric approval or confirmatory evidence is inferred.

Validation: 50 targeted pytest tests passed, including the new CLI regression
with two duplicate-name subtests (literal and escaped); neither creates a report.


## Qualification receipt files must match their references — 2026-11-07

The temporal engineering-pilot readiness audit now opens each declared provider
qualification report and verifies its SHA-256 before counting that provider.
Previously only the path/hash metadata and declaration flags were checked;
a nonexistent report with a syntactically valid hash could count. Missing,
unreadable, changed or out-of-root files (including symlinks) now leave the
provider unqualified and preserve no-go when two providers cannot be counted.

This is a byte-integrity check, not semantic validation of the report, provider
execution, configuration-to-report identity, authentic qualification or external
approval. A report may still be forged together with its hash. External review
must validate the configuration binding and runtime-native T1–T3 evidence.
The synthetic test receipt is explicitly not provider qualification evidence.
The historical 120-episode gate and candidate scientific design are unchanged.

Validation: 28 targeted pytest cases passed, including five new receipt-file
failure cases. The current real candidate still returns exit code 2/no_go:
12 source pairs verified, zero reviewed intents, zero qualified providers,
12 pending blockers, collection authorization false.

[Bjarnason et al., On Randomness in Agentic Evals](https://arxiv.org/html/2602.07150v2)
is adjacent repeated-run evidence, not a justification for promoting this gate
or treating temperature zero as deterministic. No repetition count, power
assumption or published variance estimate is transferred to our pilot. File
verification follows the missing-receipt counterexample, not a result from that
paper.


## Preserve readiness reports and input plans — 2026-11-08

Readiness CLI output now uses exclusive file creation. An existing output,
including the input plan itself, is rejected with a nonzero exit and remains
byte-for-byte intact. Previously `--output` could silently overwrite it.
Choose a new report path for each retained assessment. No report is printed
as a successful export after a creation error; ordinary no-go exports to a new
path still return exit code 2 and preserve the no-go report.

Validation: 31 targeted pytest cases passed, including three new cases for an
existing evidence file, output equal to the input plan, and a repeated export.
This prevents accidental replacement; it is not immutable storage or custody
authentication and does not authorize providers or confirmatory collection.

## Bind the exposure audit to the candidate — 2026-11-09

The generator records `candidate_content_sha256` over the parsed candidate
manifest (sorted keys, compact JSON, ASCII escapes encoded as UTF-8, no non-finite
numbers). The readiness gate checks it in addition to the plan's existing
artifact byte hashes and intent coverage. A missing or different digest adds
`exposure_audit_not_bound_to_candidate`, even if all intent IDs are unchanged.

Regenerate from the exact checkout and draft under review, in a new directory:

```bash
audit_dir="$(mktemp -d)"
python -m eval.temporal_cohort_candidate \
  --candidate data/prepilot/temporal-warning-source-drafts.json \
  --output "$audit_dir/exposure-audit.json"
sha256sum "$audit_dir/exposure-audit.json"
```

Inspect the generated inventory and matches before adopting a versioned report.
Then point the plan's `exposure_audit` reference at the new repo-relative path
and record its byte SHA-256 and registry count. Preserve the historical report;
do not attach a digest to it after the fact. The checked-in plan still returns
`no_go` (13 blockers as of this check). The binding detects stale candidate
content; it does not prove that the registry was exhaustive, that paraphrases
were absent, or that a provider never saw either variant during training.
Independent review, project split freeze and authorization remain separate.

### Bound report for the 144-episode draft — 2026-11-10

The active plan now points to
[`temporal-warning-exposure-audit.bound.json`](../../data/prepilot/temporal-warning-exposure-audit.bound.json).
This is a fresh run of `audit()` for the current manifest using the explicit
path list in the [historical report](../../data/prepilot/temporal-warning-exposure-audit.json).
All 898 input files were verified against their historical byte hashes before
the run; the per-path inventory and match map agreed with the historical report.
Among 330 extracted input strings, there was no normalized exact or contained
complete clean-input match for any of the 12 draft intents across six projects.
The report does not cover registries beyond that pinned inventory.

To reproduce this scoped replay, read the historical report's `inventory`,
verify each file against its recorded SHA-256, and pass the listed paths and
parsed current source manifest to `eval.temporal_cohort_candidate.audit`. Compare
inventories by path, since the regenerated report sorts paths. A full-checkout
scan is a separate audit and may cover a different inventory.

The plan remains `no_go` with 12 blockers. This replay clears only the
manifest-binding blocker. It does not establish novelty, screen paraphrases
or partial clauses, qualify a provider, or replace independent exposure review.

[Chen et al. (ESEM 2026)](https://doi.org/10.4230/LIPIcs.ESEM.2026.28)
found that much of the largest observed gain in their vulnerability-detection
comparison was recoverable by replaying selected context. For H2, report the
eligible denominators and alert rates beside the B3–B0 comparison on the same
held-out observations. An incremental prediction gain does not establish a
causal explanation of the lost condition. Any diagnostic replay that uses
information unavailable at its cutoff remains outside the confirmatory
feature plane.

## Count completed reviews per intent — 2026-11-11

The 144-episode readiness audit now counts an intent as reviewed only when at
least two distinct reviewer identifiers each have a valid approval bound to the
current source manifest. The gate applies Unicode NFKC normalization, trims
surrounding whitespace and folds case before deduplication. Duplicate rows
and identifier spelling variants do not supply a second approval. This check
implements the existing manipulation-admission requirement at readiness; it
does not authenticate reviewers, verify independence or adjudicate disagreement.
The candidate remains unreviewed and collection remains blocked.

## Keep unresolved reviews visible at readiness — 2026-11-12

A current-manifest receipt with a valid reviewer identifier and any missing
or non-affirmative approval field prevents that intent from counting as
reviewed, even when two other approvals are present. Conflicting receipts from
the same normalized identifier also block readiness. Old-manifest receipts
cannot satisfy or veto a decision for the current manifest.

Do not delete or overwrite dissenting responses. Keep the original responses
and pre-adjudication agreement report in private custody. A human must resolve
the discrepancy or revise or exclude the candidate under the approved protocol
before preparing a fresh readiness plan. The gate does not adjudicate, infer
assent or issue scientific labels.

## Route incomplete reviews without exposing judgments — 2026-11-13

The readiness report includes `review_status_by_intent`, keyed by candidate
intent ID: `awaiting_approvals` means fewer than two valid approvals and no
recorded unresolved current review; `unresolved` means a current receipt
requires custodian follow-up; `complete` means the declarative review check
passed. Unresolved takes precedence. The status list contains no reviewer
identifiers or judgment text. It is for the custodian: do not include it in
blinded reviewer packets or the detector feature plane. Use the private
original receipts to adjudicate; a missing recorded receipt does not establish
that nobody reviewed the item.

## Reject ambiguous readiness inputs — 2026-11-14

The readiness CLI rejects duplicate JSON object members at any depth in the
plan, including spellings that decode to the same name. The same rule applies
to the referenced source manifest and exposure audit. Their digests are
verified against the exact bytes decoded. A repeated approval field cannot
silently discard a dissenting value, and matching bytes alone do not make a
document unambiguous. Invalid input exits before a readiness report is written.
Python callers of `assess` must also reject duplicate members when decoding
the plan, since a dictionary cannot preserve them.

## Preserve the primary pilot task — 2026-11-15

The readiness gate requires `primary_task: acceptance_criteria_generation`.
A missing or different task is an invalid plan, even if every other
prerequisite is declared. The 144-episode arithmetic does not identify the
measurement task. Browser-oracle, code-generation, and verifier-coupling studies
require their own design decisions and cannot be admitted by relabeling this plan.

## Check the declared provider cost envelope — 2026-11-16

The readiness gate compares estimated cost, including the declared contingency,
against the approved cap using exact arithmetic. The CLI preserves decimal
numbers from JSON. Missing or malformed budgets, non-finite values, decimal
exponents outside the supported range, and totals above the cap keep the pilot
in `no_go`. A total exactly equal to the cap is permitted. Passing this check
verifies the declared arithmetic only; it does not approve the budget, estimate
provider prices, or authorize collection.

## Audit both variants for prior input exposure — 2026-11-17

The temporal audit now records complete normalized input matches separately for
clean and defective variants. Readiness requires both maps to cover all candidate
IDs and blocks on a match in either map. A prior clean input can contain its
own defective variant; the maps describe text overlap, not exclusive exposure.
The candidate points to the paired report. Its 898 per-file records match the
historical inventory, with 330 extracted inputs and zero hits for either variant
across the 12 intents. Earlier reports are retained. This screen does not cover
paraphrases, partial inputs, private activity, or provider training data.

## Distinguish missing exposure results from zero hits — 2026-11-18

Each candidate entry in either match map must be a JSON array of nonblank
path strings. Only an empty array records no matches for that variant. Null,
booleans, scalar strings, and arrays containing invalid entries are invalid
audit data, even if the file hash and candidate IDs match. Invalid input
produces no readiness report. The check validates representation, not the
completeness or authenticity of registry exposure evidence.

## Bind exported readiness reports to the plan — 2026-11-19

The readiness CLI includes `plan_sha256`, computed from the same input bytes
it decoded and assessed. Retain those plan bytes alongside each report. A
format-only edit changes this byte digest; it is not a canonical-content digest.
This supports matching an exported decision to its input and cannot establish
approval authenticity, immutable storage, or permission to collect data. The
Python `assess` API does not assert a byte digest for an already parsed dict.

## Verify the declared exposure registry at readiness — 2026-11-20

Readiness checks the audit inventory against the plan reference's
`registry_files`: both counts must be nonnegative integers and agree with the
inventory length. Every inventory entry must resolve to a distinct file inside
the repository and match its recorded byte SHA-256. Missing inventory, scope
count changes, duplicate resolved paths, missing files, changed bytes and paths
outside the root keep the plan in `no_go`, even when both candidate match maps
contain only empty arrays and the audit's own digest matches.

This implements a scoped evidence check, consistent with
[Cao et al.'s HOW2BENCH](https://proceedings.mlr.press/v306/cao26ag.html)
emphasis on inspecting benchmark quality evidence. Their position paper does
not validate this implementation or H1/H2. The checked-in 898-file inventory
passes this check; the candidate still has 12 other blockers, zero reviewed
intents and zero qualified providers. Six regression cases fail against the
prior implementation and pass with this check; the 75 affected tests pass.

The scope count is a declaration, not an independently approved file allowlist.
Matching hashes do not prove that the registry is exhaustive or that the match
maps were computed honestly. Reviewers must still approve the inventory and
exposure findings. Paraphrases, partial inputs, external/private activity and
provider training exposure remain outside this screen. Synthetic tests may
declare a zero-file scope; that is not evidence for a real cohort.

## Preserve checkpoint-specific comparison visibility — 2026-11-21

The supplementary comparison now includes `project_grouped_deltas_by_stage`
for T1, T2 and T3, each containing B3 minus B0 and B3 minus S-structure.
Every contrast uses exactly the same held-out episodes, target constraints and
`project_id` clusters as the existing max-prefix comparison. It reuses
`clustered_pr_auc_delta`, including its small-cluster and degenerate-support
gates; no new row-level resampling or detector fitting is introduced.

A maximum over prefixes answers a different question from a fixed checkpoint.
In a synthetic regression, B3 ranks defects at T1 while B0 has tied scores;
B0 catches up at T2. The observed AP difference is 0.5 at T1 and zero at
T2/T3 and for max-prefix ranking. These are fixture arithmetic, not pilot results.
Tests cover both two-project descriptive output and a three-project
nondegenerate bootstrap. The existing aggregate, FPR calibration, lead-time
policy, primary H2 model definitions and F1 threshold policy are unchanged.

These checkpoint contrasts are supplementary diagnostics. Do not select the
most favorable checkpoint or treat their intervals as independent confirmatory
tests. Any confirmatory checkpoint estimand or multiplicity procedure requires
an explicit prospective human decision; it is not established by this change.

### Context scope remains separate from provenance

[Poulsen et al. (DESIGN 2026)](https://doi.org/10.1017/pds.2026.10607)
report improved ambiguity-detection precision after adding project context to
a hybrid JWST dataset. This is adjacent evidence about requirement-quality
judgments, not downstream condition loss or temporal early warning. Their
context was extracted partly from the original requirements, and the supplied
context and instructions changed together. For this experiment, distinguish
allowed project context from privileged clean counterparts, omitted-condition
answers and label-plane materials. The existing content-only comparator remains
a supplementary candidate pending freeze; this paper does not establish that
provenance adds value beyond equally available content. Product triage must
expose context scope rather than present a smell flag as proof of semantic loss.

## Export rate denominators and class composition — 2026-11-22

The supplementary comparison exports `cohort_counts_by_split` for calibration
and test: observed episode and project counts, defective and nondefective
episode counts, and defect prevalence. Each detector also exports
`confusion_counts` (TP, FP, FN, TN) and precision for its existing
`episode_any_T1_T2_T3_alert` policy.

The positive outcome is `terminal_defect=1` for the one predeclared target
constraint per episode. Recall is TP/(TP+FN), FPR is FP/(FP+TN), and precision
is TP/(TP+FP). If no alerts occur, precision is null, not zero; recall and FPR
remain computable because admission requires both outcome classes in each split.
All four confusion counts sum to the observed held-out episode count. These
are pooled episode-level descriptions, not equally weighted project averages
or counts of independently sampled projects. Project bootstrap remains unchanged.

The change makes reported rates auditable and exposes class composition beside
AP. It does not alter thresholds, primary H2/F1 definitions, checkpoint scores,
the target-constraint scope, or missing-cohort admission. A zero observed FPR is
not a deployment guarantee, and precision is not a probability-calibration metric.
Three new synthetic cases cover mixed errors, no alerts and unequal class sizes;
all 50 affected tests pass. No provider was run.

### Adjacent evidence: execution-grounded acceptance tests

[Shi and Song's ReqTestAgent](https://doi.org/10.3389/frai.2026.1960601)
separates canonical compatibility from mutation strength and distinguishes
instance means from pooled mutant rates. This supports explicit metric scopes
and denominators, not importing its effect estimates. Its accepted reference
implementation and source-provided ambiguity annotations are evaluation
conditions. They do not establish a label oracle for our acceptance-criteria
generation task. Reference feedback used to repair a generated artifact would
be a separate intervention, not evidence that T1–T3 provenance alone predicts
unmitigated condition loss. The paper does not validate H1/H2 or demonstrate a
reduction in human triage effort.

## Preserve temporal comparison inputs and prior exports — 2026-11-23

The comparison CLI creates its output exclusively: an existing report, either
input file, or an existing symlink cannot be replaced through `--output`.
Use a new versioned destination for each export and retain prior evidence.
The CLI now decodes predictions and outcomes from retained byte snapshots and
computes `input_sha256` from those same snapshots. It does not reread the files
after analysis to assign a possibly different input identity.

Four regression cases reproduce overwriting against the prior implementation
and verify preservation after the change. A fifth changes both temporary input
files after analysis and verifies that the exported hashes still identify the
bytes actually analyzed. All 55 affected tests pass. Exclusive creation and
byte identity do not establish independently sealed inputs, authorship or
immutable custody; retain the exact analyzed input versions separately.
Detector scores, threshold fitting, metric definitions, project grouping and
confirmatory eligibility are unchanged.

### Boundary condition from static prompt-defect detection

[Akli et al. (Findings of EMNLP 2026)](https://doi.org/10.18653/2026.findings-emnlp.1908)
report different code-generation effects across defect types and benchmarks;
remaining sample I/O can encode a textually omitted condition. For our existing
residual-cue review, inspect examples and all permitted context as well as the
edited sentence. A syntactically valid deletion is not evidence that a condition
became unrecoverable. This is a boundary condition for interpreting H1, not a
reason to exclude null or recovered outcomes after observing them.

SpecValidator predicts description-defect categories. Its labels and scores
must not substitute for blinded terminal condition-loss labels or establish H2.
The paper is an adjacent static-input comparator reference, not a reproduction
of B0 or evidence for temporal provenance. Any learned comparator would require
a separate prospective definition and training-only fit. The independent CLI
preservation fix follows the evidence-custody contract, not an effect measured
by this paper.

## Reproduce exposure findings before readiness — 2026-11-24

For a candidate-bound audit with a verified inventory and complete match maps,
readiness reruns the existing whitespace-normalized exact/contained-input screen
over that inventory for both clean and defective variants. It compares the
per-intent path sets with the submitted findings. A disagreement adds
`exposure_match_maps_not_reproducible` and keeps `no_go`; matching file hashes
alone cannot clear an incorrectly empty result map. Path ordering does not
change the comparison.

Two new synthetic cases retain correct candidate/file/audit hashes while
suppressing matches for clean or defective inputs. They fail against the
previous gate and pass with the fix. All 77 affected tests pass. The active
898-file candidate audit reproduces, but the plan still returns `no_go` with
12 other blockers, zero reviewed intents and zero qualified providers.
No provider calls or collection authorization were introduced.

This reproduces the declared screen; it does not expand its inventory or prove
absence of paraphrases, partial-clause exposure, external/private usage or
training exposure. Independent review and frozen source custody remain required.
A mismatching report must be investigated and replaced through the reviewed,
versioned workflow; the gate does not silently repair evidence or approve it.

### Retrospective attribution is not prospective warning

[Wang et al.'s TSE survey](https://doi.org/10.1109/TSE.2026.3717765)
separates trajectory-based attribution, monitoring and enhancement and discusses
observability and repair utility as distinct evaluation concerns. Its conceptual
failure-step definition uses inevitability under feasible continuations.
Our target is observed loss of a predeclared testable condition; do not replace
that label with an irreversible-failure or responsible-agent annotation.

Rich complete traces may help retrospective debugging, while the H2 detector
may access only permitted evidence available at its T1–T3 cutoff. Diagnostic
access to T4, terminal judgments, replay outcomes or future messages must not
enter the feature plane. The survey is secondary evidence, not validation of
our detector or of this exposure implementation. For the separate product line,
measure diagnostic usefulness and saved effort directly rather than infer them
from detection or attribution accuracy.


## Reject ambiguous exposure registry objects — 2026-11-25

The exposure screen now rejects duplicate JSON object members, at every nesting
depth, in registry JSON files and each nonblank JSONL record. Decoded member
identity is used, so an escaped spelling cannot bypass the check. A malformed
registry raises a validation error before a negative exposure finding can be
used; readiness propagates that rejection. File hashes and replay alone cannot
detect a shared last-member-wins parsing error.

Eight synthetic regressions cover both variants, both formats and literal or
Unicode-escaped duplicate names; all eight failed before the correction.
A valid multiline JSONL case retains its match and input count. Two integration
cases bind the actual ambiguous file bytes to otherwise consistent negative
audit findings and verify that readiness rejects them. All 88 affected tests
pass. The existing 898-file registry still reproduces; the active plan remains
`no_go` with 12 blockers, zero reviewed intents and zero qualified providers.
No historical inputs were rewritten and no provider runtime was invoked.
The screen still cannot establish absence of paraphrase, external or training
exposure; independent review and launch authorization remain human gates.

### Rubric construction does not validate terminal labels

[Sabatucci et al.](https://doi.org/10.3390/systems14060598) propose structured
rubrics but acknowledge shared-knowledge circularity and task simplification.
Their format-convergence study does not validate our acceptance-criteria loss
labels. Retain blinded independent annotation and project holdout.
The parser correction is an independently demonstrated implementation defect.


## Preserve project identity across Unicode spellings — 2026-11-26

The supplementary temporal comparison now uses Unicode NFKC normalization before
the existing whitespace/case normalization when checking project identity.
Different raw spellings with the same normalized identity are rejected, rather
than silently merged or rewritten. This prevents compatibility characters from
placing one project in calibration and test, or manufacturing additional
bootstrap clusters. A consistently spelled Unicode identifier remains valid.

Four synthetic regressions failed against the previous comparison: two
calibration/test aliases and two aliases that inflated held-out cluster counts.
A fifth control verifies that consistently used Unicode project names preserve
the grouped results. All 60 affected tests pass. Scores, terminal labels,
constraint matching, operating-point fitting, bootstrap policy and primary
H1/H2 definitions are unchanged; this change applies to
`eval.temporal_comparison_report`, not every identity consumer in the repository.

NFKC is an integrity check, not an entity-resolution system. Cross-script
lookalikes, repository forks, shared upstream sources and related intents still
require a reviewed source-group map and frozen project assignments. A larger
cluster count does not establish independent projects or external validity.

### Assessability is not annotation correctness

[Unterbusch et al.'s preprint](https://doi.org/10.48550/arXiv.2611.07772)
finds higher perceived assessability for context-adapted requirements; behavioral
correctness was not measured. Record annotator context fit as a validity concern,
not a substitute for blinded condition-loss labels. Any corpus redesign remains
a human decision, separate from this demonstrated identity bug.


## Require explicit bootstrap validity before H2 support — 2026-11-27

`finalize_h2_claim` no longer assumes inference validity when the bootstrap
receipt or its `valid_for_inference` member is absent. Only the boolean
`true` in a mapping permits the existing effect-margin and positive-lower-bound
rule to be evaluated for support. Missing, null, false or nonboolean validity
leaves the result `descriptive_only`, including when an incoming report contains
a stale `supported` claim. The input mapping is not rewritten.

Eight new cases cover absent/incomplete/null receipts, nonboolean and negative
validity, and a positive control generated by the actual three-project grouped
estimator. Five cases fail against the previous implementation. The positive
control still supports a sufficient effect and rejects a margin above that
effect. All 77 affected tests pass. The estimand, average-precision calculation,
project bootstrap, degeneracy policy and H2 margin are unchanged.

This is a necessary local reporting check, not authentication of a supplied
receipt or proof that corpus, labels, split, providers and launch prerequisites
are valid. The active engineering candidate still returns `no_go`: 12 blockers,
zero reviewed intents and zero qualified providers. No new scientific
observations or provider-backed runtime are introduced.

### Keep raw generation separate from reviewer-finalized criteria

[Abbasi et al.'s prototype preprint](https://doi.org/10.48550/arXiv.2611.32374)
separates model outputs, human interventions and finalized criteria; it reports
no completed accuracy evaluation. For our experiment, preserve the raw T4
artifact before any review or repair. Blind annotation assesses that fixed
artifact; a reviewer-edited artifact is a separate intervention outcome and
must not overwrite T4 or its labels. For the separate product line, selection,
editing and finalization logs may support a future validation workflow, but
final acceptance or RAG context is not independent correctness evidence.


## Require the full protocol inventory at the confirmatory freeze gate — 2026-11-28

When `validate_freeze(..., require_confirmed=True)` is used, every path in the
existing `DEFAULT_FREEZE_FILES` inventory must be present before hash validation
can succeed. A manifest cannot omit the detector, split policy, annotation
rubric, agreement implementation or other listed protocol material while
passing on the remaining correct hashes. Additional hash-bound files remain
allowed. Custom candidate subsets still support offline drift checks without
granting access through the confirmatory gate.

Twenty-one synthetic regressions each remove a different required path while
retaining correct hashes for the remaining files; all fail against the previous
validator. Complete-inventory and candidate-subset controls pass after the fix.
All 27 freeze tests pass, including the current checked-in candidate manifest.
The existing hash correction in commit `1ad8550` is preserved byte-for-byte;
the real manifest remains `candidate`. The mandatory inventory itself is not
expanded or changed.

This closes a completeness bypass at the existing execution gate. It does not
authenticate a confirmation, prove outcome blindness, freeze the corpus or
supply qualified providers. The active 144-episode engineering plan remains
`no_go` with 12 blockers, zero reviewed intents and zero qualified providers.
No provider runtime or confirmation was performed.

### Comparable harness artifacts are not condition-loss evidence

[OpenRE-Bench](https://doi.org/10.48550/arXiv.2611.13925) uses a shared adapter
contract and reproducible mining snapshots. Its within-run semantic similarity
and structural verifiability scores are not our constraint-level loss labels;
its Phase 1–4 contract is not a mapping to our temporal T1–T4 definitions.
Retain the main harness as the only confirmatory evidence producer.

The paper describes post-cutoff re-mining as contamination-free. Do not adopt
that guarantee: a published training cutoff and newer issue window do not
independently establish absence of exposure, shared source content or later
provider updates. Any future corpus use requires source/license review,
project grouping, exposure screening and explicit human admission. Product
adapter interoperability remains separate from H1/H2 validation.


## Keep invalid reference material out of blinded outcome packets — 2026-11-29

Primary outcome reference constraints must be nonempty strings. The task
constructor, record-to-task preparation and exported-payload validator now
reject nulls, booleans, numbers, nested lists and objects instead of accepting
their string representations. In particular, an object containing experimental
metadata cannot become an annotator-visible reference through automatic
stringification. Existing text references, including the single-string input
form and Unicode content, retain their original wording.

Fifteen regressions reproduce the previous acceptance of nontext references at
three boundaries. Two positive controls preserve valid reference content.
All 51 affected tests pass, including annotation rubric checks and the complete
candidate-freeze consistency test. Only the annotation module's hash changes in
the candidate freeze; status, other hashes and inventory remain unchanged.
This is input integrity, not verification that a textual condition is correct,
authoritative, independent or adequately blinded. Human corpus/reference review
and label-quality checks remain required.

### Verification activity is not evidence of condition preservation

[Akour et al.](https://doi.org/10.3390/computers15110825) separate model-visible
feedback from held-out evaluation and report no significant adjusted workflow
contrast in their small code-generation study. This is not equivalence or a
test of our temporal hypothesis.

For our existing design, keep feedback, detector features and blind terminal
reference material in their declared planes. Tool calls, repairs and richer
traces remain process measures; observed preservation of each predeclared
condition requires independent assessment of the fixed T4 artifact. Do not
import the paper's workflow effects, task labels or statistical model into
H1/H2. For product evaluation, assess operational effort and independently
measured benefit separately.


## Preserve item identity in double-annotation assignments — 2026-11-30

Both requirement and primary-outcome packet preparation now require the selected
`episode_id` (or fallback `item_id`) to be a nonempty string without leading or
trailing whitespace. Previously, assignment selection stripped/stringified IDs
while annotator payloads could retain another representation. A selected item
could therefore fail to receive its duplicate assignment. Invalid IDs now fail
before export; valid Unicode IDs and existing selection policy remain intact.
This validation applies to the two batch preparation functions, not every
standalone constructor or downstream consumer.

Twenty invalid-ID regressions fail against the previous implementation. Two
positive controls verify exact agreement between selected duplicate IDs and
visible packet IDs, including row-order invariance. All 73 affected annotation,
rubric and freeze tests pass. The candidate manifest changes only the annotation
module hash and remains candidate. This removes an assignment-integrity defect;
it neither supplies independent annotators nor establishes annotation agreement.

### Goal similarity is not a condition-preservation label

[Arnaudo et al.](https://doi.org/10.1145/3816483.3818228), a Prompt-SE workshop
paper, evaluate goal extraction using embedding matching. Such scores and
generator-critic feedback cannot substitute for our blind constraint-level
assessment. Retain this as adjacent context; no hypothesis, corpus or metric
change follows.


## Reject ambiguous CSV annotation columns before agreement analysis — 2026-12-01

The CSV reader in `protocol.irr.load_annotations`, also used by
`compare_annotations`, now rejects repeated header names before consuming rows.
Python's dictionary CSV reader previously kept the last value, silently
discarding an earlier identity or judgment. A synthetic two-item example with
a repeated `mode` column produced perfect apparent agreement after overwriting
the original opposite judgments. The reader now fails instead.

The check applies to all exact duplicate header names, including optional
metadata, even when repeated values happen to agree. Unique optional columns,
reordered headers, quoted delimiters and Unicode values remain supported.
This is a CSV input-integrity check, not certification of annotation custody,
rater independence, reference validity or complete review coverage. It does
not alter the primary IRR statistic, measurement level, thresholds or bootstrap,
nor does it change other annotation input formats.

Nine new regressions fail against the old implementation; a valid-CSV control
passes before and after. All 118 affected IRR, annotation and freeze tests pass.
Only the IRR module hash changes in the candidate freeze; status remains
`candidate`. Readiness remains `no_go` with 12 blockers, zero reviewed intents
and zero qualified providers. No provider execution or collection authorization.

### Separate reporting adequacy from annotation validity

[Al-Khalifa's AACL-IJCNLP survey](https://doi.org/10.18653/2026.aacl-long.27)
finds weak agreement in its own reporting audit. Treat checklist completeness
as documentation, not label validation. Preserve independent judgments and
pilot rubric interpretation before adjudication; retain our frozen metric policy.


## Reject annotation CSV rows whose width differs from the header — 2026-12-02

The existing CSV annotation loader now rejects surplus cells and absent cells
in declared optional columns. Previously, `csv.DictReader` stored surplus cells
under a null key and the loader discarded them when selecting required fields.
A row carrying an extra judgment could therefore enter agreement analysis
without exposing that content. A missing optional cell was likewise silently
accepted. Missing or blank required values retain their existing rejection.

An explicitly empty optional field remains valid; an absent field is a
structural mismatch. Correctly quoted commas and multiline content remain
valid. No input is repaired, truncated or overwritten. The check covers
`protocol.irr.load_annotations` and its comparison helper, not every annotation
format or semantic validation. It changes no agreement formula, policy,
threshold, sampling unit or primary outcome.

Seven new regression cases fail against the previous implementation; one valid
CSV control passes before and after. All 126 affected IRR, annotation and
candidate-freeze tests pass. Only the IRR module hash changes in the candidate
manifest; its status remains `candidate`. The engineering readiness audit
still returns `no_go`: 12 blockers, zero reviewed intents and zero qualified
providers. No collection authorization or provider execution occurred.

### Industrial smell perceptions do not establish downstream effects

[Gentili and Falessi](https://doi.org/10.1016/j.infsof.2025.107823) report
context-dependent practitioner perceptions. Use this as motivation for
construct-specific measurement, not causal validation. Retain independent
constraint-loss labels; neither perceived severity nor operational activity
becomes H1/H2 evidence or validated product prioritization.


## Expose annotation coverage alongside agreement — 2026-12-03

`compare_annotations` still calculates its existing statistics on the intersection
of the two CSV item inventories. It now also returns `coverage`: input counts,
union and common counts, sorted IDs present only in A or B, an inventory-equality
flag and the explicit `intersection_only` policy. The existing `n_items` remains
the common-item denominator. Missing judgments receive no invented labels.

A synthetic example has two perfectly agreeing paired items plus unmatched
items in either or both files. Its perfect coefficients remain unchanged, while
the new accounting exposes the exclusions. Four new tests fail against the old
report; all 130 affected IRR, annotation and freeze tests pass after the change.
Tests also preserve orientation, Unicode IDs, row-order invariance and the
existing metric values. Only the IRR module hash changes in the candidate
manifest; status remains `candidate`.

Equal submitted inventories do not prove coverage of the planned double-coded
subset: both files may omit the same planned items. This helper neither
authenticates reviewers nor reconciles against an authoritative task manifest.
Such reconciliation, independence and completeness remain external gates.
No agreement formula, primary policy, threshold or bootstrap unit changes.
Readiness remains `no_go`, with 12 blockers, zero reviewed intents and zero
qualified providers. No provider execution or authorization was supplied.

### Requirement-quality detection is not terminal condition preservation

[Shefa, Iyer and Topcu](https://doi.org/10.1002/iis2.70245) report category-dependent
errors and repeated-run variation in static requirement-quality assessment.
Retain this as adjacent evidence: its issue labels and detection rates cannot
replace our independent T4 condition-loss labels or establish temporal H2.


## Reconcile CSV annotation files with the planned duplicate subset — 2026-12-04

The CSV comparison helper now accepts an optional keyword-only
`expected_item_ids`. When supplied, both files must match that exact inventory
before any agreement statistic is calculated. It rejects missing items in
either or both files and unexpected items, instead of using a smaller shared
intersection. The declaration must be a nonempty sequence of unique, canonical,
nonempty string IDs; no normalization or repair is performed.

Use the independently retained assignment manifest, not the observed CSV union:

```python
report = compare_annotations(
    annotator_a_csv,
    annotator_b_csv,
    expected_item_ids=selection_manifest["duplicate_item_ids"],
)
```

A successful checked report adds
`coverage.expected_item_inventory_checked = True`. Without the keyword, the
existing exploratory intersection report is unchanged; it makes no claim of
planned completeness. Neither mode changes agreement formulas, primary policy,
thresholds, bootstrap units or labels.

Eleven new contract tests fail against the previous API, which lacked this
keyword; they are not eleven independently demonstrated old-parser bypasses.
The passing integration control consumes a real synthetic assignment produced
by `freeze_blinded_tasks`, preserves Unicode and item-order invariance and
matches all legacy metric values. All 141 affected IRR, annotation and freeze
tests pass. Only the IRR module hash changes in the candidate manifest, which
remains `candidate`.

This checks identity coverage against the supplied declaration. It does not
authenticate its provenance or frozen status, prove reviewer independence or
validate judgments. Do not derive the expected list from completed responses;
doing so would conceal shared omissions. This CSV utility does not automatically
reconcile every annotation workflow or authorize confirmatory collection.
The real engineering plan remains `no_go`: 12 blockers, zero reviewed intents
and zero qualified providers. No provider runtime occurred.

### Preserve metric definitions rather than importing broad equivalence claims

[James's LREC overview](https://doi.org/10.63317/2wuxteb6uvcj) discusses
missingness, uncertainty and reliability versus validity. Its section 2.6
claims general two-rater nominal alpha/kappa equivalence; we do not adopt it.
For ratings `[[0, 0], [1, 1]]`, our existing estimators return nominal alpha
`-0.5` and Cohen's kappa `0.0`. Retain the independently checked formulas
and frozen policy; any estimator replacement needs explicit methodological review.


## Bind annotation reports to their analyzed input bytes — 2026-12-05

`compare_annotations` now adds `input_sha256.a` and `input_sha256.b`.
Each is the SHA-256 digest of the raw CSV bytes read for that input, including
line endings and optional columns. The comparison reads each file once, then
parses and hashes those same retained bytes. `load_annotations` uses the same
parser. Retain the original CSV files with the report so these receipts can be
checked later; metric summaries alone cannot recover the judgments.

Byte identity and metric invariance are different contracts: reordered rows or
changed ignored notes can change a receipt without changing agreement.
Different judgments can also produce identical aggregate statistics. Three new
tests check exact bytes (CRLF, Unicode and notes), this metric collision, and
files replaced during metric computation. They fail against the old report
because the receipt field was absent; they do not demonstrate that an old
receipt implementation was vulnerable. All 144 affected IRR, annotation and
freeze tests pass. Existing malformed-CSV rejection, expected-item inventory
checks and agreement formulas remain unchanged.

Receipts are content identifiers, not signatures, trusted timestamps, reviewer
authentication, proof of independence, valid labels or an authentic frozen
assignment. Inputs are read sequentially; this is not an atomic snapshot across
files, nor protection against concurrent writes during a read. Retain
independently controlled assignments and source files. This CSV helper does not
automatically impose receipts on every annotation workflow or certify the
entire evidence chain. The parser now retains each full CSV in memory.

Only the IRR module hash changes in the candidate manifest; status remains
`candidate`. Engineering readiness remains `no_go`: 12 blockers, zero
reviewed intents and zero qualified providers. No provider-backed collection,
authorization, new scientific label or H1/H2 result was produced.

### Keep structural specification scores separate from condition preservation

[Darif et al.'s workshop study](https://doi.org/10.1109/REW72749.2026.00056)
uses conditional structural/slot metrics and a weighted composite. These do
not establish our per-constraint preservation outcome or temporal H2.
Keep project holdout and repeated runs; do not substitute within-dataset
examples or low temperature. No metric, hypothesis or primary-task change.


## Reject malformed quoted annotation CSV records — 2026-12-06

The raw-snapshot parser now uses `csv.DictReader(..., strict=True)` and
translates `csv.Error` into `ValueError("malformed annotation CSV")`.
The loader previously accepted an unterminated quoted notes field that consumed
the following intended record, then discarded the notes. Equal inventories and
raw-byte receipts could still describe the resulting smaller parsed inventory;
neither check establishes syntactic validity. A comparison could also reach an
undefined-alpha error after corruption instead of diagnosing malformed CSV.

Six new contract cases cover an unterminated header field, an unterminated
record field and trailing characters after a closing quote, through both
`load_annotations` and `compare_annotations`. All fail against the old
implementation, although the degenerate comparison cases already raised
unrelated metric errors. A valid writer-produced control preserves escaped
quotes, commas, Unicode IDs, CRLF, multiline notes, explicit empty notes,
exact planned inventory and raw-byte hashes. All 151 affected IRR, annotation
and candidate-freeze tests pass.

This is the standard Python CSV parser's strict dialect behavior, not a claim
of exhaustive RFC conformance, semantic validation or coverage of every import
format. Validity of labels and reviewer independence remain separate gates.
Malformed files are rejected without repair or overwrite; correct the source
under controlled provenance and rerun. Agreement formulas, thresholds, primary
task, H1/H2, feature/label boundaries and project-level inference are unchanged.
Only the IRR module digest changes in the candidate freeze; status remains
`candidate`. The fresh engineering audit still returns `no_go`: 12 blockers,
zero reviewed intents and zero qualified providers. No provider runtime occurred.

### Annotation governance motivates checks without proving causal paths

[Saeeda et al.](https://doi.org/10.1109/RE68928.2026.00008) explicitly treat
their qualitative DAG edges as propagation hypotheses. Preserve that limit:
our reproducible import check does not validate a causal explanation, independent
annotation, H1/H2 or product effectiveness. The parser defect was found directly,
not inferred from that source.


## Reject unreviewed fields in blinded requirement-task packets — 2026-12-07

`validate_blinded_payload` now accepts exactly the established requirement-task
fields: `item_id`, `presented_text`, `rubric_version` and
`duplicate_subset`. Existing explicit forbidden-field and missing-field errors
remain. Any additional key raises `ValueError("blinded payload has an invalid
field set")`; the validator does not silently strip or repair the packet.

Previously, a complete payload with extra `condition`, `provider_name`,
`terminal_label`, `trace` or nested `metadata` could pass this checker.
A neutral future extension also passed without a contract review. Six new cases
reproduce that acceptance, then verify rejection without modifying the input.
A positive control uses real synthetic output from `freeze_blinded_tasks`,
preserving Unicode, multiline text and duplicate-selection identity.
All 158 affected annotation, IRR and freeze tests pass.

The producer already emitted only those four fields. This closes a standalone
validator gap; it does not demonstrate that previously emitted packets leaked.
The primary outcome packet already has its own exact-field check and is
unchanged. Allowed-field values, visible identifiers, presentation/UI behavior,
file names and human procedures may still reveal experimental information.
Exact keys do not prove semantic blinding, independence, label validity or an
absence of leakage throughout the experiment. Review the actual final packets
and distribution channel before annotation. A future optional field requires
explicit contract review rather than validator permissiveness.

Only the annotation protocol module hash changes in the candidate manifest;
status remains `candidate`. The fresh engineering readiness audit remains
`no_go`: 12 blockers, zero reviewed intents and zero qualified providers.
No provider collection, new labels, H1/H2 claims, metric or primary-task changes
occurred.

### A quality-category corpus does not supply condition-preservation labels

[GitReq](https://doi.org/10.1109/SERA69989.2026.11618658) is a classification
resource, not our paired outcome corpus. Its filtering can exclude precisely
the ambiguous cases we study. Any intake still requires license/provenance,
constraint and manipulation review. Neither zero-shot evaluation nor public
source lineage proves non-exposure during model training.


## Validate blinded packet scalar values without coercion — 2026-12-08

The requirement and primary-outcome payload validators now share strict scalar
checks after their existing field-set checks. `item_id`, the visible text
field (`presented_text` or `generated_acceptance_criteria`) and
`rubric_version` must be nonempty strings. `duplicate_subset` must be a
boolean: integers 0/1 and the string "false" are rejected. Whitespace is used
only to test emptiness; valid original text is not trimmed or rewritten.

Previously, exact allowed keys could carry objects with experimental metadata,
nulls or invalid rubric values. The outcome checker even tested text through
`str(...)`, so a null or mapping could satisfy its nonempty check.
Twenty new contract cases fail against the previous implementation. Nineteen
were accepted; the blank outcome-text case was already rejected, but with a
different diagnostic. Two positive controls preserve Unicode, multiline and
surrounding whitespace, both actual boolean values and input immutability.
All 180 affected annotation, IRR and candidate-freeze tests pass.

This is a validator boundary, not a claim that historically emitted packets
contained these values. Record constructors and visible strings may still encode
experimental information; a JSON string containing metadata is still text.
This change is not semantic sanitization, full rubric-version authorization,
identifier anonymization, proof of independence or experiment-wide absence of
leakage. Review the actual packet and delivery UI before annotation.
Existing reference-constraint list checks and forbidden-field rejection remain.

Only the annotation protocol module digest changes in the candidate manifest;
status remains `candidate`. The fresh engineering readiness check still reports
`no_go`: 12 blockers, zero reviewed intents and zero qualified providers.
No providers were executed. H1/H2, primary task, labels, metric formulas,
thresholds, project grouping and the feature/label boundary are unchanged.

### Schema validity and semantic preservation require different evidence

[Huang et al.](https://doi.org/10.1109/RE68928.2026.00030) evaluate compilation
separately from semantic diagram alignment and acknowledge incomplete behavioral
equivalence. Retain that distinction here: passing packet structure checks does
not validate condition-preservation judgments, H2 or product effectiveness.
The payload bug was directly reproduced, not inferred from this study.


## Reject non-text requirement sources before packet rendering — 2026-12-09

The requirement-task producer now checks the selected source value before any
string conversion. A truthy mapping, list, number or boolean in
`presented_text`, `requirement_text` or `prompt` raises `ValueError` rather than
becoming annotator-visible text. Existing alias precedence and valid textual
content remain unchanged. Structured generated outcome artifacts retain their
separate serialization contract.

The strict payload validator added earlier could not detect this case:
`str(...)` had already flattened the source object into an allowed string.
For example, a source mapping carrying condition or oracle metadata could be
rendered into the requirement text despite an exact four-field payload.
Twelve synthetic regressions reproduce acceptance by the old producer; all
reject after the change. Three positive alias controls preserve original
Unicode, multiline/surrounding whitespace, duplicate selection and field sets.
All 195 affected annotation, IRR and candidate-freeze tests pass.

This reduces one concrete source-coercion path; it does not prove semantic
blinding. A metadata-bearing string is still text. Review actual content,
identifiers, filenames and the delivery interface before distribution. The
candidate freeze updates only this module's digest and remains `candidate`;
no corpus freeze, independent human annotation, provider qualification or
runtime authorization is implied. H1/H2, feature/label separation, primary task,
metrics and project grouping are unchanged.

### Human-facing warning usefulness remains a separate experiment

[Broccia et al.](https://arxiv.org/abs/2608.21298) motivate evaluating assisted
review separately from standalone detection. Their novice crossover study
does not establish professional benefit or universal harm. Assistance/training
rules and any human-facing product evaluation remain human decisions.


## Preserve private annotation source and selection evidence — 2026-12-10

The CLI `scripts/prepare_blinded_annotation.py` now refuses existing output
destinations and requires distinct resolved task/selection paths before it
creates either output. This also prevents an output from replacing the existing
input. Existing files, directories and symbolic links, including dangling links,
are rejected; repeated exports require fresh destination names. Output creation
uses mode `x`, so a destination appearing after preflight is not overwritten.

Previously `write_text` replaced prior task/selection evidence and could replace
the source episode file. Equal output paths produced a prepared status even
though the selection manifest replaced the task rows. Fifteen new cases expose
these failures: thirteen returned prepared; two directory cases already failed,
but with uncontrolled I/O errors. Four positive controls preserve both
requirement/primary-outcome contracts over JSON/JSONL inputs, Unicode, selection
hashes and source bytes. All 214 affected annotation, IRR and freeze tests pass.

This is overwrite protection, not an atomic two-file transaction. A late I/O
failure can leave incomplete newly created outputs; the command exits 1 without
a prepared receipt. Retain those files for inspection and select new output
paths rather than assuming a complete handoff. The script does not delete
partial or previous evidence. Existing private-path enforcement remains.

The current freeze inventory does not include this CLI; its manifest and
candidate status are unchanged. This change creates no labels, human approvals,
qualification receipts or provider calls. The fresh engineering readiness audit
still reports no_go: 12 blockers, zero reviewed intents, zero qualified providers.
H1/H2, the acceptance-criteria primary task, project grouping and feature/label
boundaries remain unchanged.

### Test-code smells are not temporal condition-loss labels

[Ouédraogo et al.](https://doi.org/10.1145/3838597) study cross-sectional Java
test-smell profiles, not temporal propagation. Keep these maintainability
signals separate from independent condition-loss labels; no detector rate,
zero-support convention or taxonomy is adopted here.


## 2026-12-11 — reject ambiguous annotation source JSON

The private annotation preparation CLI rejects duplicate JSON object members
before freezing tasks. Apply the same rule to every JSONL row, the JSON envelope
and all nested objects. Repeated identical values and escape-equivalent member
names are also ambiguous and rejected. Distinct objects may reuse member names;
array values are not deduplicated. Source bytes remain unchanged and failures
produce no prepared receipt or new task/selection outputs.

This prevents silent replacement of reference constraints, identities or
generated artifacts during parsing. It cannot recover ambiguity already lost
in a decoded mapping and is not a semantic-label or leakage certificate.
Thirteen negative regressions reproduced the old behavior; two positive
controls and the existing affected suite pass (229 tests total).
The current freeze inventory excludes this CLI; no freeze manifest or scientific
eligibility changed. Human reference review and runtime authorization remain gates.

### Generation mitigation is distinct from temporal detection

[Wang et al., ASE 2025](https://doi.org/10.1109/ASE63991.2025.00275)
evaluate multimodal acceptance generation. Their atomic coverage evaluation is
relevant; retrieval/refinement benefits do not establish T1–T3 warning validity.
Keep mitigation evaluation separate from H1/H2; adopt no additional baseline
without an explicit design decision.


## 2026-12-12 — primary artifact admission and instrument threats

Primary outcome record conversion must not turn booleans or numeric scalars into
annotator-visible acceptance-criteria text. Reject them with ValueError before
packet preparation. Preserve existing text verbatim and existing mapping/list/tuple
serialization; nested numeric or boolean fields within those containers remain
permitted. This is a structural admission rule, not semantic validation of a
criterion or container. Missing/blank artifacts remain invalid.

Twenty-one negative regressions expose the previous boundary behavior (sixteen
unsafe admissions and five uncontrolled constructor errors); eight positive
controls preserve valid formats and aliases. All 258 affected tests pass.
Refresh only the changed implementation digest in the candidate freeze inventory.
Candidate status does not imply a confirmed design or collection authorization.

### Repetition and trajectory inspection have different evidential roles

[Reiter et al., UncertaiNLP 2026 workshop](https://doi.org/10.18653/2026.uncertainlp-main.20)
separate repeated-run reliability from task-design sensitivity. Future auxiliary
LLM annotation must declare its instrument settings and undergo sensitivity
review; confidence cannot substitute for independent human outcome labels.

[Li and Storhaug, ResponsibleSE/FSE Companion 2026 workshop](https://doi.org/10.1145/3803437.3805548)
propose retrospective trajectory summaries, with success/failure supplied to
their summarizer. Such summaries are diagnostic context, not admissible H2
prefix features. Preserve the T1–T3 cutoff and paired B0/B3 test.


## 2026-12-13 — content-bound annotation handoff

New annotation-selection/v1 manifests add annotation_tasks_sha256, computed over
the ordered visible packet list using JSON with sorted object keys, UTF-8,
ensure_ascii=False, separators=(",", ":"), and allow_nan=False.
selection_sha256 covers the entire manifest except selection_sha256 itself,
including the new content digest. These hashes bind parsed logical content,
not raw JSONL formatting or file bytes.

Use validate_annotation_packet_binding(tasks, selection) after reading a trusted
private export and its retained receipt. The preparation CLI also checks before
writing. Changes to visible requirements, artifacts, references, rubric,
duplicate flags or packet order fail the content check; manifest edits fail its
checksum. The verifier checks binding only, not packet semantics, signatures,
origin authenticity or the scientific validity of labels.

The duplicate draw remains seeded from IDs before labels. Hidden condition,
provider and oracle metadata remain excluded from visible packets and their
digest. Custody manifests/digests belong to the label plane and must not become
H2 predictor features. They do not certify leakage absence.

This is an additive field for new candidate receipts. Older manifests without it
remain historical evidence, but the content-binding verifier rejects them.
Do not rewrite old receipts or represent them as content-bound. Any new handoff
needs regenerated packets/receipt and the applicable human review.
The candidate freeze changes only the implementation digest; it stays candidate.
Three regressions demonstrated the old substitution gap; 276 affected tests pass.

### Positioning and auxiliary-inference limits

[Habiba and Wagner](https://doi.org/10.1007/s00766-026-00483-8)
situate AI-specific monitoring within established requirements-at-runtime work.
Treat the narrative agenda as positioning, not proof of an exclusive novelty
gap. Their T1–T3 tension names are unrelated to this protocol's checkpoints.

[Lee et al., ICML 2026](https://proceedings.mlr.press/v306/lee26bl.html)
account for both judge calibration and evaluation uncertainty under stated
assumptions. Their iid intervals cannot be transferred directly to project
clusters. Retain human outcome labels and project-level inference; adopt no
new estimator without an explicit methodological decision.


## 2026-12-14 — read-only verification before annotation handoff

Keep selection_sha256 from the preparation command's receipt in a separate,
trusted private record. Before handing off or consuming exported packets, run:

```bash
python scripts/verify_blinded_annotation.py \
  --tasks /private/annotation/tasks.jsonl \
  --manifest /private/annotation/selection.json \
  --expected-selection-sha256 ORIGINAL_PREPARATION_SELECTION_SHA256
```

Replace the uppercase token with the original 64-character lowercase hexadecimal
digest. Do not obtain it from the manifest currently being checked; replacing
both files and recomputing their hashes must not establish a new trusted anchor.

The command reads private JSON/JSONL only, checks the retained receipt plus
packet/manifest bindings and visible contract consistency, and prints
binding_verified with counts and selection_sha256 on success.
Failures exit nonzero with no success receipt. Both paths must remain outside
the repository. No file is rewritten, repaired, deleted or uploaded.
The CLI does not generate human labels or approve the source, rubric or split.

This verifies canonical parsed content rather than raw file bytes. A successful
check does not establish source authenticity, semantic label validity,
annotation independence, leakage absence or scientific eligibility.
A compromised original receipt remains a threat. Legacy unbound manifests
remain historical; they are rejected for this content-bound handoff.
The unchanged freeze inventory and candidate status confer no launch authority.
Twenty-six new cases plus the existing affected suite pass (302 tests).

### Revised operational-monitor antecedent

[Automata v2](https://arxiv.org/html/2608.23670v2) adds repeated training CV
and outcome-aware variants. Preserve the task-failure versus constraint-loss
distinction and train-only fitting. Supervised state features cannot be described
as label-free; no comparator or B0/B3 definition changes here.


## 2026-12-15 — provider identity and online-auditing scope

Before counting declared qualified providers, normalize each identity with
Unicode NFKC, trim outer whitespace and case-fold. Compatibility spellings of
the same identifier cannot clear the two-provider prerequisite. Preserve truly
distinct normalized identifiers. Three failing regressions plus one positive
control now pass; the entire readiness suite passes 73 tests.

This is identifier deduplication, not verification of provider independence.
Human review must still resolve brand/reseller aliases and shared infrastructure
and inspect authentic runtime qualification evidence. The live candidate
continues no_go with zero qualified providers; no fixture declaration grants
collection authority. The unchanged freeze inventory remains candidate.

### Online warning is an antecedent, not the thesis novelty claim

[AgentForesight v3](https://arxiv.org/html/2605.08715v3) already audits prefixes.
Alarm emission time differs from attributed error step; localization alone does
not prove warning timeliness. Use emission clocks for this study's lead time.
Do not backdate alerts, equate task failure with constraint loss, import silver
labels or discard recovered runs. Preserve independent labels and the planned
cohort. Additional endpoints or auditor baselines require human design decisions
before freezing; no H1/H2 definition changes here.


## 2026-12-16 — lineage digest admission and literature transfer boundaries

Constraint-lineage ingestion requires a SHA-256 string with 64 lowercase ASCII
hexadecimal characters. Existing outer-whitespace normalization is retained;
non-string coercion and non-hexadecimal encodings are rejected. This validates
encoding only: actual requirement/hash correspondence and runtime provenance
still need independent qualification. Thirteen new contract cases and the
affected runtime/atomic-obligation/freeze suites pass 60 tests. Only the changed
checkpoint module's candidate-freeze digest is refreshed; no freeze is approved.

### Operational detection and judge consensus do not establish H2

[Shamiullah, REALM 2026 workshop](https://doi.org/10.18653/2026.realm-1.56)
demonstrates operational telemetry as a failure-screening antecedent. Its
whole-trace/artifact-derived features do not establish pre-T4 availability or
condition-loss detection. Preserve operational B0; admit only measurements
available by the same prefix cutoff in B0/B3, excluding final artifact size and
future full-run totals. Retrospective results cannot serve as early-warning
validation. Domain-dependent signals and OR-gate false alarms motivate explicit
calibration and operational triage evaluation, not an automatic product claim.

[Kohli, arXiv:2605.29800v1](https://arxiv.org/html/2605.29800v1), a preprint
without a verified peer-reviewed venue, reports correlated errors across model
judges. Do not treat model count, provider diversity or consensus as evidence
of independent labels. Keep independent blinded human annotation and project
clustering; neither model votes nor repeated judgments increase the number of
independent projects. No automated adjudication, Kish estimator, new endpoint
or comparator is adopted. Such changes require a human methodological decision
before freezing. The full assessments and credibility ratings are recorded in
the existing literature matrix under 2026-12-16.


## 2026-12-23 — nested context events must respect the T3 cutoff

Pre-final checkpoint context events may name only T1, T2 or T3. At complete
AgentExecution validation, every such event must end at or before the enclosing
tool.completed end time. If an episode not_before boundary is provided, the
event must also start at or after it. Bounds are inclusive and compared as
timezone-aware instants, not timestamp strings. Context preparation may precede
the first provider call, so that call is not used as an inferred episode start.
Legacy executions with no context events retain their existing behavior.

Eight regressions reproduced admission of inconsistent records before this
change; all 13 new cases and the affected suites pass 76 tests. Refresh only
the checkpoint module's digest in the candidate freeze inventory. Neither
admission checks nor synthetic replay qualify a real provider or authorize
collection. These checks cannot authenticate clocks, establish complete capture
or certify stage-specific causal ordering. Rejected records remain apparatus/
admission failures for review, not scientific condition-loss labels.

### Harness scoring is not prospective semantic-loss evidence

[Trial by Trace, arXiv:2610.32285v1](https://arxiv.org/pdf/2610.32285v1)
is a preprint distinguishing task outcomes, harness-criterion verdicts,
candidate mechanism links and validated propagation. Its selected-run matrix,
outcome-conditioned treatment of not-exercised criteria and retrospective
semantic scoring cannot supply independent labels or pre-T4 features here.
In particular, terminal Agent success must not determine a T1–T3 feature;
an unsupported evidence selector does not establish observed semantic loss;
a co-occurring or activated candidate link does not establish causality.
Keep raw evidence, measurement/admission status and independently blinded
condition-loss labels distinct. Preserve repeated runs and their original
identities; do not report a recovery-selected archive as stochastic replication.
No score, label source, comparator, endpoint, H1/H2 definition or primary task
is changed. The existing matrix records the assessment and remaining limits.


## 2026-12-30 — unambiguous provider responses and annotation boundaries

The staged runtime rejects duplicate decoded JSON object members before T1,
T2 or terminal response validation, including nested objects, escape-equivalent
names and identical duplicate values. This prevents silent last-member-wins
replacement inside the measurement instrument. Existing valid wrappers and
distinct objects with the same field names remain supported.

The existing explicit stage-attempt limit is unchanged: default rejection
stops the stage and does not request a later stage; a configured retry may
recover on a subsequent unambiguous response. Do not erase already emitted
checkpoints or classify a failed T4 response as missing earlier execution.
This change does not add raw-failure archival or complete retry-cost accounting;
those remain separate collection-qualification concerns.

Eleven regressions reproduced old-decoder acceptance. Fifteen new cases and
the affected runtime/context/atomic-obligation/checkpoint/freeze suites pass
92 tests. Refresh only the staged-runtime module digest; the manifest remains
candidate. This rejects one apparatus ambiguity, not all semantic leakage or
condition loss. Do not manufacture scientific labels from parser exceptions.

### Consensus and calibration require separate validity evidence

[Hossain et al., EMNLP 2026](https://doi.org/10.18653/2026.emnlp-main.2037)
find that prompt unanimity can retain systematic annotation errors. Their
fixed-label classification, extraction rules and valid-only macro-F1 population
do not validate this thesis's independent condition-loss labels or metric
denominators. Keep invalid/admission failures distinct from semantic verdicts;
report coverage and missingness under the frozen policy rather than silently
dropping difficult outputs.

The paper's proposed unlabeled ECE screening is a methodological tension:
conventional empirical calibration error needs independently referenced
correctness. Record that limitation rather than treating confidence as verified
calibration. Do not import its screening/routing thresholds or replace blinded
human annotation with unanimity. Any auxiliary automated-annotation or product
routing experiment requires a separate human decision and labeled calibration
evaluation before adoption. H1/H2, B0/B3, the primary task and project grouping
are unchanged; the full assessment is in the existing literature matrix.
