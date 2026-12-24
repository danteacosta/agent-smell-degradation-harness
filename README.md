# Agent Smell Degradation Harness

**Current thesis direction (December 2026):** requirement smells in agent skills. Start with the
[skill-smells guide](docs/skill-smells/README.md) and the
[draft confirmatory protocol](docs/skill-smells/protocol.md). The web-application study below is earlier, separate evidence.

**Research snapshot, 2026-10-05:** the [confirmatory-frame screening](docs/research/2026-10-05-confirmatory-screening-results.md) is complete: 367 candidates, 162 provisionally eligible, eight projects. These are screening decisions, not new E2E observations. Frame/design approval, independent mapping audit, frozen selection and qualified browser oracles remain pending. The [46-case A/B/C result](docs/research/2026-10-04-selected46-results.md) and [17-case historical result](docs/research/2026-10-05-historical-arm-results.md) remain separate exploratory evidence.


**Research status:** the [historical E2E closure](docs/research/2026-09-30-natural-e2e-closure.md) preserves the latest ten-requirement pilot counts and unknown outcomes. The [literature-bound smell audit](docs/research/2026-09-30-literature-validated-smell-audit.md) separates candidate smell mappings from ordinary requirement changes. The [E2E evidence matrix](docs/thesis/e2e-evidence-matrix-20260925.md) covers the controlled omission series; the [thesis status review](docs/research/masters-state-review-20260922.md) records the formal H1/H2 limits. These are distinct exploratory results, not a pooled confirmatory estimate.

The [context-recoverability audit](docs/research/2026-10-01-e2e-recoverability-audit.md) maps existing interventions to outcomes and remaining contextual cues, separates passing ties from failing ties, and provides reproducible public-packet accounting.

The [2026-10-01 three-case E2E replication](docs/research/2026-10-01-three-case-e2e-replication.md) records 54 new provider calls and browser runs: a repeated RealWorld null case, OpenProject target-failure case and Paperless mixed case, with public reports and screenshots. These are repeated requirements, not a broader confirmatory sample.

The [historical source triage](docs/research/2026-10-01-historical-blind-review-protocol.md) records two exploratory model readings of all ten old/new changes before revealing their E2E outcomes. It preserves disagreements and does not replace independent human review.

The [Paperless barcode A/B/C pilot](docs/research/2026-10-01-paperless-barcode-abc-pilot.md) preserves two new 18-generation browser runs separately. After a first-run prompt confound was diagnosed, the revised run yielded one isolated omission defect, two ties and three unknown comparisons for one requirement; it does not establish H1.

**Product scope:** advisory constraint diagnostics for coding agents. Given a specification and a live trace, show which condition may have lost traceability, at which checkpoint, and with what evidence. Automatic semantic approval, defect prevention and product usefulness have not been validated. Deterministic policy checks remain separate from the confirmatory thesis protocol.

The [local trace integrity gate](docs/research/2026-10-09-local-trace-emission-gate.md)
checks emitted bytes before task evaluation and metric publication. Its receipts
remain on the runner host; independent custody and authenticated authorship are
not established.

**Current evidence boundary:** without human calibration, semantic judgments are
advisory diagnostics, not validated approval or blocking decisions. Deterministic
contract failures remain distinct. The [annotation-free evaluation track](docs/research/annotation-free-evaluation.md)
provides 12 synthetic evaluator controls and an offline scorer while H1/H2 remain
gated by independent human labels. The calibration-queue freezer selects a
project-stratified probability audit before a disjoint signal-enriched triage
queue; it prepares later review without creating labels or relaxing the gate.
The fail-closed [annotation study charter](data/annotation/annotation-study-charter.candidate.json)
makes staffing, rehearsal, packet custody, exception handling and governance
explicit before distribution. Validate a private completed copy with
`python scripts/validate_annotation_charter.py`; a valid charter is process
readiness, not a semantic label or permission to bypass independent review.
Run the new regressions without dependencies:
`python -m unittest discover -s tests -p test_judge_controls.py -v`.

The [real control run](docs/research/evaluator-control-results.md) exposed zero
deletion sensitivity in both evaluated judge configurations (72 calls,
US$0.008785). Four executable contracts provide auxiliary implementation checks;
the [temporal analyzer and prospective protocol](docs/research/temporal-warning-protocol.md)
prepare early-warning measurements without claiming an empirical benefit.
The [prompt-repair study](docs/research/judge-prompt-comparison-results.md)
preserves an incomplete comparison and a separate 16/16 successful schema
smoke. The [expanded v2 comparison](docs/research/judge-v2-expanded-results.md)
completed 384 calls and detected all constructed omissions with both providers;
natural-artifact validation remains pending.

That synthetic success did not transfer to the
[96-call source diagnostic](docs/research/source-diagnostic-results.md).
The subsequent [48-call v3 development study](docs/research/scoped-judge-results.md)
also failed its frozen gate: evidence quotations exceeded the length contract or
were absent from the artifact. Its 96 evaluation calls were not dispatched.
Main-cohort generation remains paused. These are completed diagnostic findings,
not estimates of semantic preservation or H1/H2 results.

The experimental [artifact-addressed evidence audit](docs/research/artifact-addressed-evidence.md)
resolves citations to exact artifact segments and rejects invented or stale IDs.
Try `python -m eval.evidence_addressing --demo` without provider credentials.
Its toy demonstration includes an irrelevant but resolvable citation: locator
integrity does not establish semantic support. No provider run or pilot release
is part of this command.

The [offline v3/v4 comparison interface](docs/research/addressed-comparison.md)
prepares a matched 48+96-call plan and audits supplied responses. It preserves
historical custody and itemizes a shared-budget proposal without releasing
reservations. It has no provider-dispatch path; passing its offline response
rules does not authorize an experiment.

The separate [live coordinator](docs/research/addressed-comparison-live.md)
enforces approved budget succession and receipt-derived development/evaluation
gates. Even a passing auxiliary comparison cannot release the main cohort.
The [completed v3/v4 development comparison](docs/research/addressed-comparison-results.md)
produced valid evidence responses in 24/24 v4 calls versus 10/24 v3 calls.
V4 matched 23/24 construction answers, but abstained on one long omission,
failing its frozen gate. All 48 calls have verified usage (US$0.028024);
the 96 evaluation calls remain unattempted.

The subsequent [whole-context v4/v5 comparison](docs/research/qualified-evidence-results.md)
completed 48 calls at US$0.032449. Both arms matched 23/24 construction vectors;
v5 corrected one omission decision but failed a required partial-observation
decision. Its evaluation and main collection remain blocked.

**Research questions:** RQ1 measures degradation induced by defective requirements; RQ2 tests whether pre-final, oracle-free observability improves deployable warning. RQ3 evaluates clarification only when that optional extension is enabled.

Design for this wedge: [wedge-first reliability check spec](docs/superpowers/specs/2026-07-22-wedge-first-reliability-check-design.md)

Offline twin of [`rag-reliability-harness`](https://github.com/danteacosta/rag-reliability-harness) for measuring requirement-smell-induced semantic degradation in LLM agent episodes.

Evaluation task coverage is configured through domain adapters: acceptance-criteria generation is the primary task, traceability is a completed-episode validator, and code generation remains an optional adapter. The default configuration preserves the existing `codegen` and `test_gen` benchmark coverage.

[![eval-gate](.github/workflows/eval.yml/badge.svg)](.github/workflows/eval.yml)

## Wedge check (local / CI)

```bash
python -m wedge --fixture demo-clean     # approve
python -m wedge --fixture demo-smelly    # clarify (smell + direct policy)
python -m wedge --fixture demo-degraded  # warn (terminal-label regression)
make wedge-check
```

Consumer wiring guide: [docs/wedge.md](docs/wedge.md)

## Constraint replay gate (pre-merge)

The canonical pre-merge path is the offline replay gate. It consumes an ARP
2.0.5 legacy replay trace (read through the ARP 3.0 compatibility surface) and adds constraint-level preservation
evidence; it does not replace tracing systems such as OpenTelemetry, Phoenix,
or Langfuse. The checked-in fixtures are synthetic and non-confirmatory.

```bash
python -m replay --fixture clean --json out/report.json --sarif out/report.sarif
# arbitrary public bundle:
python -m replay --bundle path/to/bundle --json out/report.json --sarif out/report.sarif
```

The command runs without provider credentials after one dependency install and
returns `0/10/20/30` for approve/warn/block/invalid-contract. JSON and SARIF
are deterministic, and the GitHub Action uploads both as artifacts so fork
pull requests remain reviewable. See the [ARP contract](https://github.com/danteacosta/agent-reliability-protocol),
the sister [RAG reliability harness](https://github.com/danteacosta/rag-reliability-harness),
and [the thesis/product boundary](docs/thesis-product-boundary.md).

The demo workflow keeps Code Scanning upload disabled because its synthetic
block is intentionally an alert. A real installation can set the repository
variable `REPLAY_UPLOAD_SARIF=true` after replacing the fixtures with its own
policy-approved bundle; fork pull requests continue using the artifact
fallback.

## Confirmatory trace boundary

Confirmatory collection emits native ARP 3.0 records under
`agent-smell-degradation/v1`. It accepts only a single instrumented runtime
execution that returns T1 interpretation, T2 plan, T3 execution checkpoints,
and the resulting artifact together. Prompted checkpoint summaries, stubs,
mocks, and replay remain non-confirmatory. T4 artifact/evaluation data is
stored only in the label-plane profile extension and is excluded by the
deployable feature loader.

Context management is an explicit operational factor. The primary pre-pilot
condition is `no_compaction`; the clean/smelly ×
`no_compaction`/`compaction_stress_test` matrix is a separate protocol and
interaction check, not an addition to the 120 primary episodes or to the H1/H2
estimands. Redacted events record operation, trigger, timestamps, measured
UTF-8 context sizes, checkpoint identity and a context hash; raw prompts,
artifacts, labels and private reasoning are excluded. See the
[context-management control note](docs/research/2026-09-01-context-management-control.md).

The secondary mechanism proxy `typed_compaction_stress_test` keeps
requirement/constraint blocks in an article-inspired hard lane and compacts
other context under the same fixed budget. T1 also records bounded
`atomic_obligations`, and T3 binds them to constraint hashes without storing
obligation text. The post-collection report
`python -m eval.context_interaction --episodes PATH --output REPORT`
computes the clean/smelly by context difference-in-differences. These
mechanism observations are descriptive and do not modify H1, H2 or the smell
taxonomy.

## Flow

```mermaid
flowchart LR
  pairs["pairs (clean | smelly)"]
  agent["provider adapter (stub/replay/live)"]
  prov["provenance JSONL"]
  oracle["oracles / validators"]
  eval["eval metrics (paired Δ)"]
  gate["gates (CI thresholds)"]
  wedge["wedge check (approve|warn|clarify)"]

  pairs --> agent --> prov --> oracle --> eval --> gate
  prov --> wedge
  oracle --> eval
```

## Failure modes

| Mode | What breaks | Reproduce |
|------|-------------|-----------|
| **smell-blind** (FM1) | Agent ignores smell signals; paired degradation rises | `python -m eval.simulate_regressions --mode smell-blind` |
| **oracle-mismatch** (FM2) | Validators disagree with semantic oracle | `python -m eval.simulate_regressions --mode oracle-mismatch` |
| **provenance-collapse** (FM3) | Semantic provenance skipped; observability blind spot | `python -m eval.simulate_regressions --mode provenance-collapse` |

Each mode is injectable for ATDD: pre-harness baseline catch rate 0.0 → post-harness 1.0.

## Quickstart

For the reviewed Linux x86_64 / CPython 3.12 runtime candidate, use the hash-locked
bundle instead of a fresh resolution:

```bash
python scripts/dependency_bundle.py
dependency-bundle/runtime/bin/python -m pytest -q
```

`requirements-linux-py312.lock` covers runtime, live SDK, development and build
dependencies. `requirements-arp.lock` binds the wheel built from the pinned ARP
source. The script refuses a changed wheel hash, and the evaluation CI consumes
these locks. Archive the generated wheels for subsequent offline installations.
This new environment still requires provider qualification; it does not replace
historical runtime snapshots. The dependency advisory report and recovery/resource
commands are in [the runtime review](docs/research/runtime-security-review-20260913.md).

Exploratory recovery restores complete, immutable T1--T3 execution receipts and
validated per-judge plus consolidated result receipts bound to the frozen run
and cost ledger. It never recreates checkpoint timestamps from cached text.
Completed generation and judging work is skipped after restart without another
provider call. Terminal status is committed only after both the private run
report and redacted public report are durably written. An interruption during
that final commit leaves a resumable `finalizing` checkpoint; resumption rebuilds
the reports from receipts without another provider call. A request accepted
remotely but not durably received remains ambiguous and blocks; this is not
provider-side exactly-once execution or power-loss qualification.

For ordinary development using the older partial constraints:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -c constraints.txt -e ".[dev]"
make all
```

The Make targets use the active project interpreter. In automation, the
equivalent explicit form is `PYTHON=.venv/bin/python make all`; no globally
installed `pytest` executable is required.

After dependencies are acquired and cached (or supplied in `./wheelhouse`),
replay can execute offline with `pip install --no-index --find-links
./wheelhouse -c constraints.txt -e .`. The constraints pin the ARP release and
test/runtime packages; because ARP is a direct VCS dependency, a clean machine
still needs a one-time acquisition/build step before offline installation.

`make all` runs `test` → `eval` → `simulate` → `gate` in order (see [interop contracts](docs/interop.md)).

Optional: pass a single failure mode to simulate:

```bash
make simulate MODE=smell-blind
```

## Data note

Requirement pairs are seeded from **MesaFlow** as a local, curated starting set. MesaFlow is a development seed — not a peer-reviewed claim of external validity for thesis or production use.

## V4 scientific contract

Acceptance-criteria generation is the primary workload; traceability is an external completed-episode validation; code generation is optional. The feature plane consumes only pre-final evidence, while the independent label plane owns terminal evaluation. The principal scientific output is an observability boundary map across workload, defect family, checkpoint, model and deployment metrics—not a new requirement-smell taxonomy.

The reproducible pre-pilot uses 12 intents × clean/smelly variants × 5 replications and writes manifests, episodes, events, artifacts, labels, features and analysis. Run it with `make prepilot`.

Before spending provider or annotation budget, run `python -m eval.prepilot_readiness`. The fail-closed [pre-pilot launch pack](docs/research/prepilot-launch-pack.md) binds the 120-episode design to two qualified runtime-native provider/model configurations, a licensed and manipulation-checked corpus, blinded double annotation, leakage and reproducibility gates, advisor authorization, and an approved cost envelope. The checked-in candidate intentionally returns `no_go`; passing this gate authorizes only the non-confirmatory pre-pilot.

The license-first [pre-pilot corpus screening](docs/research/prepilot-corpus-screening.md) records admitted, conditional, secondary, and rejected source families. In particular, public availability is not treated as redistribution or derivative-use permission, and project diversity cannot be manufactured from documents, modules, or paraphrases.

The [pre-pilot unlock plan](docs/research/prepilot-unlock-plan.md) now provides
the native OpenAI/DeepSeek smoke, private corpus-intake validator, blinded
primary-outcome packet preparation, usage/cost export, reproducibility bundle,
and [advisor approval memo](docs/research/prepilot-approval-memo.md). These
tools prepare evidence; they do not promote an incomplete corpus or an
unapproved budget to a green readiness gate.

The acceptance boundary, estimands, leakage rules, split invariants, and product policy are documented in [Thesis and Product Boundary](docs/thesis-product-boundary.md). Confirmatory H2 uses an `h2-features/v3` structural manifest with raw-feature version `pre-final/v4`, recomputes its contents from hash-bound T1/T2/T3 traces, binds each checkpoint to the first non-Tier-B event of its expected type (the same observation used by the extractor), fits fixed nested B0–B3 models with one estimator, calibrates only on calibration, and evaluates B3−B0 once on test. No family is selected by training PR-AUC. The precision plan must use simulation method `frozen_test_project_cluster_bootstrap_pr_auc_delta-v3`, prove its simulation accounting, and divide supported outcomes by every planned simulation. If any test-project cluster makes a one-class project-bootstrap resample possible, the eventual H2 interval is descriptive-only until coverage for a conditional interval is established; this decision does not depend on the sampled seed or draw count. A pre-pilot manifest must contain 12 independent source intents; 24 intents/6 projects is a pilot floor, while confirmation requires a frozen split-aware precision plan, at least 60 intents/12 projects as an unconditional floor, and at least 6 projects/24 intents in the untouched test partition. The historical 220-intent/36-project candidate failed outcome-blind v3 diagnostic regeneration at every planned effect scenario and must not be frozen. A 288-intent/36-project grid point is only an unfrozen candidate for the central scenario. Its provenance increment is a latent score parameter rather than an effect size on the primary ΔPR-AUC scale; scientific calibration, the weak-effect design, and the Monte Carlo decision rule remain unresolved.

The offline engineering mutation gate `python scripts/check_split_mutation_gate.py` runs in an isolated temporary copy during `eval-gate`. It removes the project and source-intent crossing guards one at a time and requires the corresponding leakage regression test to fail for the expected reason. This protects the H2 split implementation; its two killed mutants are neither scientific labels nor evidence for H1/H2.

The focused `python scripts/check_feature_plane_mutation_gate.py` gate likewise runs in a temporary copy before the full suite. Three isolated mutations test the pre-final feature boundary: a T4 checkpoint disguised as a tool event, a pre-final event after T4, and a canonical label attribute. Each has a dedicated regression test and must fail for the intended reason. These engineering checks do not validate semantic labels, H1/H2, or the generated artifacts.

The current orientation and related-work review is versioned in [2026-08-10 orientation review](docs/research/2026-08-10-orientation-review.md). It records the novelty boundary, EASY alignment, direct comparison with prefix monitors, and the evidence still required before a confirmatory claim.

The deduplicated [literature matrix](docs/research/literature-matrix.md) records
evidence status, methods, limitations, credibility, and the concrete
incorporation decision for each reviewed source.

The master's scope, academic contribution, non-claims, and chapter boundary are
maintained in the [Master's Thesis Proposal in Google Docs](https://docs.google.com/document/d/1sio6UiAciypbKGu7mbs8nlQJv2xvc3t888SvaShmB2w/edit). H1/H2 remain
planned conditional claims until the external data, provider, annotation,
preregistration, and shadow-pilot gates pass.

## Requirements-smell discovery

**Oracle qualification warning:** the combined discovery runner's live mode is
temporarily quarantined before any provider initialization. The
[source-to-oracle audit](docs/research/behavior-oracle-review-20260911.md) found
unresolved assumptions in the current ARTA fixtures, including an unsupported
1000-user maximum. Both behavioral and acceptance-criteria outcomes are affected.
Offline bundles remain reproducible and explicitly marked
`blocked_semantic_review` / `fixture_pipeline_check_only`; they are not semantic
validation. Reopening requires a reviewed, versioned corpus and oracle plus runtime
qualification. Other runners and the primary H1/H2 protocol are unchanged.

The [revision candidate packet](docs/research/oracle-revision-candidate-v1.md)
prepares source-contract decisions for all twelve cases. Run
`python -m label_plane.oracle_review` for the offline, hash-pinned comparison of
four partial-oracle candidates against eight historical references. Unknown
points remain unscored; the report is a sensitivity check, not provider evidence
or permission to reopen the quarantined runner.

The discovery track makes the advisor's clean-versus-smelly comparison
executable. It uses 12 source-traceable ARTA requirements from six projects,
creates a controlled pair for each one, generates acceptance criteria and a
small side-effect-free Python function, then runs hidden tests that exercise
the removed condition. The offline run needs no provider credential:

```bash
make discovery
make discovery-verify
make discovery-efficacy
```

The compact, reviewable bundle is stored under
`artifacts/experiments/runs/<run-id>/`. It includes generated clean/smelly
code, hidden-test reports, source diffs, metrics, episode records and corpus
provenance. This is discovery evidence only; live-provider, licensing,
blinded-label and preregistration gates remain separate.

The second phase evaluates the verifier itself. It reads only the portable
`observable-traces/` prefix (T0--T3) and produces `verification/decisions.jsonl`
before joining the post-artifact behavior labels. Its report measures recall,
precision/F1, clean false-alert rate, clean-versus-smelly paired
discrimination, first-signal checkpoint/lead time, runtime/provider cost and
project/smell strata. A `descriptive_only` status means that the frozen
discovery rule pack produced an auditable controlled result; its point
estimates are development diagnostics, not evidence of effectiveness on new
requirements or a universal efficiency claim.

The hardened v7 rerun uses five repetitions of the deterministic offline stub.
This produces 240 total decisions: 120 `test_gen` decisions that are
observability-only and 120 raw `behavior_codegen` rows. The primary efficacy
matrix deduplicates those repetitions by `(intent_id, variant, task_family)`,
leaving 24 unique behavior cases. Wilson 95% intervals are reported on those
unique cases (and on the 12 complete clean/smelly pairs); repeated stub rows
are a pipeline-stability check, not independent model evidence. The v7 run is
therefore useful for validating the detector and artifact pipeline, but it does
not establish LLM generalization, production latency/cost, or population-level
precision.

The v8 screening also contains a deliberate detector comparison. The frozen
`natural-lexicon/v1` baseline is a lower bound: it only asks whether a small
fixed vocabulary occurs. The `contextual-linguistic/v1` comparator adds broader
linguistic cues and explainable structure signals for quantities, conditions,
actors, responses and possible pronoun antecedents. Its source-label results
are diagnostic only, but the comparison demonstrates the intended design: the
detector should produce evidence and a review question, not silently convert a
word hit into a semantic verdict. The redacted per-case audit is stored in
`error-analysis.json`; semantic error categories remain pending independent
expert review.

This is consistent with the literature: Smella treats smell detection as a
lightweight supplement to reviews, Paska combines NLP with controlled-language
patterns and recommendations, and recent work on embeddings/LLMs still warns
about label quality, overfitting, domain shift and inconsistent evaluation.
The next detector phase must therefore compare lexical triage, contextual
linguistic features and provider-backed semantic adjudication on new,
project-held-out requirements, then measure whether alerts improve hidden-test
behavior through revision and code generation.

The v8 contextual comparator was assembled retrospectively while investigating
the lexical failures. Its metrics are diagnostic pipeline evidence, not a
blind superiority comparison; the next run must freeze the detector using only
training/calibration projects before evaluating held-out projects.

The real two-judge panel smoke is analyzed in [the 2026-08-30 smoke
report](docs/research/2026-08-30-llm-panel-smoke-analysis.md). It validates the
private operational path and measured-cost handling, but remains separate from
the master's runtime-native pre-pilot, human-label, and confirmatory data
gates.

One detector regression was fixed before v7: the completeness rule now uses
word boundaries, so `all` inside `shall` cannot suppress the
`incomplete_completeness_scope` signal. The ERTMS omission case can still be a
genuine false negative when the omitted supervision scope is absent from the
final requirement text. On macOS, behavior reports use `trusted_fixture`,
which executes checked-in reference functions in the parent process with
restricted builtins; it is not a production subprocess sandbox. Real-model
evaluation remains a separate run requiring two provider/model configurations,
independent repetitions, measured cost/latency/error rates, and Linux/CI
sandbox execution.

The current collection blocker and acceptance checklist are documented in [confirmatory data acquisition](docs/research/confirmatory-data-acquisition.md). The checked-in seven-source seed is development-only. `RuntimeCheckpointAgent.from_provider()` supplies a staged OpenAI/Anthropic-compatible producer whose bounded T1/T2/T3 events precede terminal generation; empirical qualification on two real configurations is still required. `LiveAgent.observe_checkpoints()` remains a nonconfirmatory prompted snapshot, and offline replay remains schema validation rather than thesis evidence.

The [panel validity and constraint-lineage update](docs/research/2026-08-28-panel-validity-and-provenance-update.md) documents the current operational safeguards: full panel runs require a configured conservative cost/attempt cap, panel consensus remains exploratory with mandatory plus stratified human review, and every T3 interpreted constraint has a hash-bound pre-final lineage to planned checks and validation observations. No T4 criterion, oracle, terminal label, or chain-of-thought is included in that lineage.

The scientific and commercial moat audit is recorded in [2026-08-10 moat stress test](docs/research/2026-08-10-moat-stress-test.md). Its conclusion is intentionally conservative: the stack is protocol-ready with a promising wedge, but the moat is not demonstrated until external data, independent labels, provider diversity, adoption, and ROI evidence exist.

The executable customer-validation sequence and metric schema are in the
[product pilot protocol](docs/product-pilot.md). It starts in shadow mode and
does not treat synthetic replay outcomes as customer evidence.

## Offline overlays

Offline overlays add deployable baselines, analysis reports, and an optional live experiment path without changing the core CI gate.

| Command | Purpose |
|---------|---------|
| `make analysis` | Run synthetic happy + smell-blind demos; write explicitly non-confirmatory `eval/analysis_report.json` |
| `make experiment` | Live experiment entrypoint (refuses without credentials; use `--stub-as-live` for offline schema demo) |
| `pip install -e ".[live]"` | Optional OpenAI adapter (`agents/live.py`); raises `NotConfiguredError` without API key |

Analysis and experiment exports are gitignored; `make gate` still reads only `eval/last_run.json` from `make eval`.

## Optional clarification extension

Clarification and rewrite experiments are optional extensions. They do not block the pre-pilot, pilot, defense, or the core CI pipeline; when enabled, their effect is reported as conditional E3 rather than a mandatory thesis claim. The RQ3-admissible policies (`structured_rewrite` and `targeted_clarification`) use only the received requirement plus an independently supplied clarification answer. Development-only oracle upper bounds are reported separately and can never support RQ3.

| Command | Purpose |
|---------|---------|
| `make extension-clarification` | Compare `direct`, two oracle-free RQ3 policies, and two explicitly excluded oracle upper bounds; write `eval/mitigation_report.json` |
| `make extension-dissertation` | Build the optional extension report bundle |

The default runner, pre-pilot and CI use `direct`; clarification experiments opt in explicitly through the extension commands. Independently sourced answers can be passed to `run_eval(..., clarification_answers={intent_id: answer})`. Legacy names `rewrite` and `clarify` fail closed because they do not state whether oracle access is allowed. The trade-off report is conditional E3, not an unconditional mitigation claim. Export guide: [docs/dissertation/README.md](docs/dissertation/README.md).

## Pre-experiment tooling

### Local Codex subscription demonstration

`agents.codex_cli.CodexCLIProvider` uses the official CLI with saved ChatGPT
authentication, without forwarding API keys or falling back to Platform billing.
It is a separate exploratory adapter, not a qualified replacement for the
API-backed pre-pilot. It rejects strict API output-token caps and records
subscription usage with USD cost unavailable. Use a current CLI supporting
`exec --ignore-user-config --ephemeral --json`; check `codex login status`.

```bash
python -m eval.codex_demo --output /absolute/new/private/run-directory \
  --codex-bin /absolute/path/to/current/codex --model YOUR_AVAILABLE_MODEL \
  --replications 3
```

This runs 18 completions over three original illustrative policies, using a
frozen common oracle for each pair. It requires Docker and the pinned Linux
ARM64 Python image, qualifies the real executor before generation, preserves
failed/null/reverse outcomes, and refuses an existing output directory. It
does not resume ambiguous calls. Review all outcomes, not only the contrasts.
The natural-source discovery quarantine and confirmatory gates remain active.
See [the master's status review](docs/research/masters-state-review-20260914.md)
and [the acceptance plan](docs/research/codex-subscription-plan-20260914.md).

For the separately scoped original language-control pilot:

```bash
python -m eval.codex_demo --profile language_controls_v1 \
  --output /absolute/new/private/language-run \
  --codex-bin /absolute/path/to/current/codex --model YOUR_AVAILABLE_MODEL \
  --replications 2 --stop-at YOUR_TIMEZONE_AWARE_ISO_DEADLINE
```

This schedules 24 episodes over two dependent ambiguity-twin clusters and two
meaning-preserving negative-wording controls. It freezes both intended and
alternative interpretation tests; the model receives neither oracle. Results
are grouped by cluster and arm, without a pooled smell-effect estimate. The
legacy `defective` arm means rewritten text here, including controls that are
not defects. Provider failure stops further dispatch; remaining planned rows
stay `not_executed`. A deadline stops new dispatch, not an already running call.
This assistant-reviewed engineering pilot does not admit cases to the natural
corpus or qualify H1/H2. See the
[design](docs/superpowers/specs/2026-09-14-language-controls-pilot-design.md).
The [completed 24-episode pilot](docs/research/codex-language-controls-results-20260914.md)
records all interpretation contrasts, passing controls and evidence hashes.

Prepare draft first-reading forms for independent candidate review, offline:

```bash
python -m eval.language_review --output /absolute/new/private/review-packet --seed 20260914
```

Each of six forms contains exactly one text from each of four clusters. Give
each reader only one form; keep the other forms and `custodian/` separate.
The command preserves the original texts, leaves human fields empty and writes
a hash receipt last. It neither calls a model nor admits a corpus or distributes
anything. Prior exposure must be recorded before claiming an unprimed reading.
See the [candidate-admission checklist](docs/research/language-candidate-admission-checklist-20260914.md).

Repository-level browser/API cases use a separate fail-closed gate. A candidate
must bind the requirement revision, pre-feature and known-good commits,
implementation and test paths, user-observable interaction, and one shared
scaffold and oracle frozen before variant assignment. It also requires a
distinct meaning-preserving rewrite-control requirement and an independently
bound manipulation review, so ordinary wording sensitivity is measured rather
than silently attributed to the smell. The known-good implementation must
pass and the same oracle must kill a targeted mutant; both executions and all
four reviews are hash-bound. Approved mapping, manipulation, oracle and rights
reviews must use four distinct pseudonymous reviewer identities. This enforces
role separation but does not itself prove reviewer expertise or independence.
Tests generated separately from clean and smelly requirements are ineligible.

```bash
python -m eval.repository_case_admission --manifest /absolute/private/case.json
```

Before admission, prepare four private, role-isolated review packets from a
custodian-controlled source file:

```bash
python -m eval.repository_case_review \
  --source /absolute/private/repository-review-source.json \
  --export /absolute/new/private/repository-review-packet
```

The exporter gives mapping, manipulation, oracle and rights reviewers only the
materials needed for their criterion. Completed forms are recorded immutably
against the export receipt, then assembled only when all four roles are present:

```bash
python -m eval.repository_case_review \
  --export /absolute/private/repository-review-packet \
  --completed-form /absolute/private/mapping-completed.json \
  --response-output /absolute/new/private/mapping-response.json

python -m eval.repository_case_review \
  --export /absolute/private/repository-review-packet \
  --responses /absolute/private/{mapping,manipulation,oracle,rights}-response.json \
  --assembly-output /absolute/new/private/review-assembly.json
```

The assembly emits the exact `reviews` records consumed by the admission gate
and rejects changed materials, mixed exports, missing roles and case-insensitive
reviewer aliases. It remains non-confirmatory: distinct identifiers and isolated
packets do not establish reviewer expertise, organizational independence or the
correctness of an approval.

The [four-project screening](docs/research/repository-e2e-candidate-screening-20260916.md)
records TodoMVC, RealWorld, StrictDoc and CaSS as candidates, not admitted
evidence. LLM-generated tests and LLM judges remain candidate-generation and
diagnostic tools; executed, frozen E2E assertions are the behavioral label, and
independent semantic review is still required.
The [TodoMVC Escape dossier](docs/research/todomvc-edit-escape-screening-20260917.md)
binds the priority candidate to exact upstream revisions and corrects the
observable contract to same-session UI behavior; Vue persistence is outside
that candidate's oracle.

After independently freezing the strengthened Cypress oracle, a qualified
checkout can rehearse the unchanged gold/mutant command and emit a hash-bound
receipt without calling a provider:

```bash
python -m eval.todomvc_escape_qualification \
  --checkout /absolute/todomvc \
  --output /absolute/private/todomvc-escape-receipt.json \
  -- bash -lc \
     "npm --prefix examples/vue run build && \
      npx start-server-and-test server http://localhost:8000 \
      'cypress run --browser electron --env framework=vue --spec cypress/e2e/spec.cy.js --reporter junit --reporter-options mochaFile=todomvc-qualification-junit.xml'"
```

The build belongs inside the unchanged command so both the gold source and the
mutated source produce the bundle exercised by Cypress. The runner verifies the
exact upstream revision and blobs, requires both edit-mode-exit assertions,
requires a fresh JUnit report for each arm, and changes only the reviewed Escape
binding. A kill requires the named Escape test to fail with the expected
original-title DOM assertion; the JUnit report need not include the actual text
value. Missing reports, crashes and unrelated failures do not qualify. Raw logs and JUnit reports are retained beside the v2 receipt in its
`.evidence` directory. The component is restored on normal exceptions, Ctrl-C
and SIGTERM (forced process termination such as SIGKILL cannot run cleanup).
The output remains an oracle rehearsal, not H1 evidence.

The separate exploratory three-arm collector is intentionally one-shot. Its
`--destination` must be an absolute, previously absent path outside this
repository. The collector creates the private root with mode `0700`, publishes
mutable JSON atomically with mode `0600`, and refuses symlinks or special files
instead of omitting them from the receipt. These are custody controls for future
runs; they do not retroactively change the retained TodoMVC pilot, establish
semantic correctness, or authorize provider calls.

The current TodoMVC persistence browser instrument has a [27-control semantic
selector qualification](docs/research/persistence-selector-qualification-20260923.md);
the [frozen pilot result](docs/research/persistence-results-20260923.md) remains
separate.

Offline preflight before live LLM runs (secret-free; default CI unchanged):

| Command | Purpose |
|---------|---------|
| `make dry-run` | Write `runs/<run_id>/manifest.json` and `prompts/*.txt` with no API calls |
| `python -m eval.experiment --mock-live` | Exercise `LiveAgent` + `MockTransport` under `runs/` |
| `python -m eval.thesis_analysis --episodes PATH` | H1 paired-degradation tables and negative-boundary flags |
| `make thesis-analysis` | Analyze `eval/last_run_episodes.jsonl` after `make eval` |
| `python -m eval.h2_detection` | Group-split detector comparison for deployable pre-final signals |

Pair loading validates schema; oracle scoring is tolerant of extra artifact keys. IRR utilities live in `protocol/irr.py` with annotation templates under `data/annotation/`.

## Design & sister harness

- Full design spec: [docs/superpowers/specs/2026-07-20-agent-smell-degradation-harness-design.md](docs/superpowers/specs/2026-07-20-agent-smell-degradation-harness-design.md)
- Wedge-first strategy: [docs/superpowers/specs/2026-07-22-wedge-first-reliability-check-design.md](docs/superpowers/specs/2026-07-22-wedge-first-reliability-check-design.md)
- Sister narrative and shared contracts (no shared code): [docs/interop.md](docs/interop.md) — parallel layout with `rag-reliability-harness` (`eval/`, `gates/`, `observability/`, threshold-driven gates, injectable failure modes, offline-first CI).
