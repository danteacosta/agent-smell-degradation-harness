# Literature matrix

Last updated: 2026-12-10
Canonical policy: deduplicate by DOI, then by normalized title. A source enters this
matrix only after its abstract and the relevant method, results, and limitations
have been read. Product-only sources must not support scientific claims.

| Source | Year / venue / status | Question and data | Method | Main result | Limitations and threats | Thesis relevance | Experiment relevance | Product relevance | Concrete action | Credibility |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| [Suriadi et al., *Event log imperfection patterns for process mining*](https://doi.org/10.1016/j.is.2016.07.011) | 2017, *Information Systems*, peer-reviewed | Which recurring defects in event logs warrant systematic checks? Eleven patterns distilled from process-mining practice; one case study and a researcher/practitioner questionnaire. The accessible publisher material does not give the questionnaire sample size. | Pattern catalogue, case-study application, and questionnaire on recognition, importance, and usefulness. | The authors demonstrate the patterns' use in a case study and report practitioner evaluation; this does not establish that all log errors are covered or that cleaning improves downstream agent prediction. | Domain is organizational process mining, not LLM-agent traces; pattern set is intentionally incomplete, and the accessible material does not expose enough questionnaire detail to assess sampling. | Trace quality is a prerequisite for interpreting T1–T3, not evidence for H1/H2. | Require unique event IDs and strictly increasing sequence numbers before a trace can supply confirmatory H2 features; preserve the separate checkpoint-order and hash checks. | A future diagnostic should distinguish invalid provenance from semantic requirement loss. | Add strict trace-identity/order regression tests to the feature manifest; do not turn log-quality checks into scientific labels. Search/read: 2026-09-29; abstract, publisher method/evaluation summary, and stated incompleteness reviewed. | 8/10: peer-reviewed journal article with case-study and practitioner evaluation; transfer is indirect and accessible sample details are limited. |
| [Frattini et al., *Applying bayesian data analysis for causal inference about requirements quality: a controlled experiment*](https://doi.org/10.1007/s10664-024-10582-1) | 2025 volume (published 22 November 2024), *Empirical Software Engineering*, peer-reviewed | Do passive voice and ambiguous pronouns affect downstream domain modeling? 25 university/industry participants modeled four natural-language requirements. | Randomized-order factorial crossover; evaluates missing/superfluous entities, missing/wrong associations and duration with frequentist and Bayesian analyses; records context factors and shares a replication package. | Ambiguous pronouns had a stronger effect, especially on wrong associations; passive voice had a minor effect. Domain knowledge may mitigate some errors, with substantial uncertainty. Effects vary by quality factor and measured attribute. | Four short requirements and a contrived domain-modeling task; volunteer sample, possible sequence/carryover effects, limited interaction power and unvalidated context measures. Neither LLM agents nor acceptance criteria were studied. | Supports an activity- and outcome-specific account of requirement quality; cannot establish H1/H2 or transfer its effect sizes to code generation. | Keep criteria, ordinal artifact severity and browser behavior distinct; freeze the endpoint and its unit before confirmatory sizing. Retain null and recovery cases instead of selecting only successful omissions. | Prioritize diagnoses by demonstrated downstream loss in a defined workflow, not a universal smell score. | Add an explicit endpoint decision gate to the existing research roadmap; seek advisor approval before promoting browser failure to a confirmatory endpoint. | 9/10: peer-reviewed controlled experiment with disclosed methods, data and replication package, but a small human domain-modeling sample limits transfer to agents. |
| [Peng et al., *A Data Annotation Requirements Representation and Specification (DARS)*](https://doi.org/10.48550/arXiv.2512.13444) | 2025, arXiv preprint under review | Whether annotation-specific requirements can reduce recurring quality failures; an automotive perception demonstration and analytical mapping to 18 previously identified annotation-error types | Design-science artifact combining a six-field negotiation card with atomic standard, edge-case and exception scenarios; authors map artifact fields to error causes | The authors report at least one proposed mitigation for each error; the card maps to 29/44 root causes and the scenario specification to 18/44 | No observed before/after annotation study; simplified automotive example; researcher-authored mapping may be biased; informal partner feedback; generalization and industrial deployment remain future work | Treat the human-label process itself as a requirements object with explicit traceability, exceptions and governance | Bind roles, rubric and queue hashes, rehearsal, hand-off, feedback and exception behavior before packet distribution | Suggests a future customer-facing review-policy contract, but does not validate product value | Add a fail-closed annotation-study charter; do not treat charter completion as label quality evidence | 6/10: transparent 17-page preprint with explicit artifact and threats, but no peer review or observed effectiveness |
| [Vogelsang et al., *On the Impact of Requirements Smells in Prompts*](https://doi.org/10.1109/ICSE-NIER66352.2025.00016) | 2025, ICSE-NIER, peer-reviewed | Whether requirement smells affect automated requirement-to-code traceability; two LLMs and five simple-game projects | Controlled smelly variants; trace-existence and line-level tracing outcomes | Small significant effect for trace existence, but no significant line-level effect | Short NIER paper; one downstream task; small/simple projects; effects are task- and metric-dependent | Direct evidence that a smell is a risk indicator, not the outcome itself | Keep H1 task-specific and preserve separate outcome dimensions | Supports task-specific diagnostics rather than a universal smell score | Retain missing-condition as the controlled primary family and avoid universal claims | 8/10 |
| [Liu et al., *Lost in the Middle*](https://doi.org/10.1162/tacl_a_00638) | 2024, TACL, peer-reviewed | Whether long-context models use relevant information equally across positions; multi-document QA and key-value retrieval | Controlled placement of relevant information across context positions | Performance is often best near the beginning or end and worse in the middle | Retrieval/QA tasks are not software-engineering agents; does not test compaction | Establishes context position as an alternative mechanism for constraint loss | Fix no-compaction primary condition and record context position/size metadata | Motivates warnings when context state is unknown | Keep as a validity control, not a new causal treatment | 9/10 |
| [Deng et al., *AgentPro: Enhancing LLM Agents with Automated Process Supervision*](https://doi.org/10.18653/v1/2025.emnlp-main.506) | 2025, EMNLP, peer-reviewed | Whether automated step-level supervision improves agents; FEVER, HotpotQA, ALFWorld, and WebShop | MCTS labels intermediate steps by whether a continuation reaches the ground-truth answer; a process reward model guides rejection-sampling training; three seeds | Reported gains include 6.32 percentage points on HotpotQA and improvements on all four benchmarks | Requires expensive full-parameter training and extra inference; domains are not SE; step labels depend on terminal ground truth | Strong comparator for process-level evidence, but not proof that pre-final signals are independently predictive | Treat any outcome-derived process label as label-plane data; never use it as a T1–T3 feature in H2 | Process scoring may become a future remediation component after independent validation | Add an explicit process-supervision circularity boundary; do not add PRM training before the pilot | 8/10 |
| [Rondon et al., *Evaluating Agent-Based Program Repair at Google*](https://doi.org/10.1109/ICSE-SEIP66354.2025.00038) | 2025, ICSE-SEIP, peer-reviewed | Whether an agent can repair enterprise bugs; published program reports 182 bugs, including 82 human- and 100 machine-reported bugs | Passerine agent, 20 trajectory samples per bug, test-based plausibility plus manual semantic-equivalence review | Plausible and semantically equivalent rates differ sharply by bug source; multiple trajectories expose stochastic opportunity | Industrial internal environment limits replication; program-repair outcomes differ from acceptance criteria | Supports external-validity caution and stochastic agent evaluation | Preserve replication IDs, repeated runs, and semantic review beyond terminal pass/fail | Supports cost-aware best-of-N only as a product experiment, not thesis evidence | Keep five repetitions in the pre-pilot and report provider cost per episode | 8/10 |
| [Zerhoudi et al., *The Compaction Cliff in Long-Running AI Agent Memory*](https://arxiv.org/abs/2608.22752) | 2026, arXiv preprint | Whether repeated context compaction preserves constraints in long-running agents | Cross-model compaction experiments and typed-memory mechanisms | Reports steep rule-survival loss under repeated compaction and proposes typed preservation | Not independently peer-reviewed; recent; mechanism and reported magnitudes need replication | Motivates a secondary mechanism, not a replacement hypothesis | Atomic obligations, compaction telemetry, and the separate interaction test | Typed hard lanes may improve a future integrity gate | Retain as secondary stress-test motivation only | 6/10 |
| [Motger et al., *Characterizing Datasets for LLM-based Requirements Engineering*](https://arxiv.org/abs/2510.18787) | 2026, systematic mapping preprint | How public LLM4RE datasets differ in provenance, accessibility, reuse, and RE descriptors; 62 datasets from 45 primary studies | Systematic mapping with a public catalogue and extraction scheme | Licensing, availability, granularity, labels, and domain are necessary selection descriptors; accessibility changes over time | Preprint; scope is public LLM4RE datasets rather than controlled agent episodes; dataset documentation can be incomplete | Supports transparent corpus provenance without changing the causal claim | Require an immutable source revision reference in addition to source URL, rights review, hashes, and project ID | A reusable integrity gate can expose source lineage and reuse constraints | Upgrade corpus intake to require `source_revision_url` and `source_revision_id` | 6/10 |
| [Koo et al., *Benchmarking Cognitive Biases in Large Language Models as Evaluators*](https://doi.org/10.18653/v1/2024.findings-acl.29) | 2024, Findings of ACL, peer-reviewed | Whether LLM evaluators exhibit cognitive biases; preference rankings from 16 LLMs across four size ranges | CoBBLer probes six biases, including egocentric preference for a model's own output, and compares machine with human rankings | Bias indicators appeared in about 40% of model comparisons; average human-machine rank-biased overlap was 44% | Text-quality ranking is not acceptance-criterion coverage; findings do not estimate bias for OpenAI or DeepSeek configurations used here; pairwise ranking differs from the single-artifact rubric | Supports the existing rule that LLM judgments are exploratory label-plane evidence only | Record and stratify every exploratory judgment as self or cross; never pool the two relations silently | Enables bias-aware diagnostics before human review, but cannot replace human annotation | Add fail-visible self/cross relation telemetry to private evidence and redacted reports | 8/10 |
| [Ahmed et al., *Can LLMs Replace Manual Annotation of Software Engineering Artifacts?*](https://doi.org/10.1109/MSR66628.2025.00086) | 2025, MSR, peer-reviewed Distinguished Paper | When LLM ratings can safely replace some human annotation; six LLMs, ten tasks, and five prior SE datasets | Compares human-human, human-model, and model-model agreement; evaluates confidence-based selective delegation | Model-model agreement predicts human-model agreement at task level, but no confidence threshold allowed complete human replacement across the studied tasks | Discrete labels, no free-form annotation, possible repository contamination, and no analysis of model bias or demographics | Supports keeping machine judgments outside confirmatory ground truth | Treat model-model agreement as a feasibility diagnostic; require blinded human calibration before any mixed human-LLM delegation | May reduce future annotation cost only after task-specific calibration | Preserve full human annotation for H1/H2; add a no-delegation boundary until human-model calibration exists | 9/10 |
| [Cho et al., *Metamorphic Testing of Large Language Models for Natural Language Processing*](https://doi.org/10.1109/ICSME64153.2025.00025) | 2025, ICSME research track, peer-reviewed | Whether metamorphic relations expose faulty LLM behavior without a label for every input; published metadata reports 38 relations, four models, and about 550,000 tests | Systematic search for NLP relations; automated source/follow-up execution; accessible author manuscript implements 36 relations on four tasks and manually classifies 967 violations | The manuscript reports an 18% mean violation rate and 62% true positives in the inspected violations; metamorphic and labeled oracles detect complementary failures | Natural-language transformations and semantic comparisons create substantial false positives; no requirements task; input transformation/model dependence; final metadata and accessible manuscript differ in experiment counts | Supports metamorphic checks as an auxiliary oracle, not confirmatory semantic ground truth | Use constructed relations to triage cases for later human review; keep results outside H1/H2 labels and report transformation validity separately | Supports CI regression triage when prompt/model changes increase relation violations | Preserve the annotation-free boundary and prioritize human review of violations rather than treating them as labels | 8/10: peer-reviewed, large study and released artifacts; transfer and manuscript-version mismatch limit certainty |
| [Lee et al., *Are LLM-Judges Robust to Expressions of Uncertainty?*](https://doi.org/10.18653/v1/2025.naacl-long.452) | 2025, NAACL long paper, peer-reviewed | Evaluator robustness; EMBER has 2,000 QA and 823 instruction-following instances | Five judges; marker perturbations, human filtering, accuracy and verdict switches | Judgments change under epistemic markers | English text; QA/instruction following, not requirement semantics | Separate evaluator artifacts from degradation | Add synthetic correctness and invariance controls; do not assume hedges preserve requirements | Uncalibrated judgments need review | Implement isolated judge controls; preserve H1/H2 | 8/10: peer-reviewed, public benchmark and explicit methods; task transfer limited |
| [Van der Meer et al., *Annotator-Centric Active Learning for Subjective NLP Tasks*](https://doi.org/10.18653/v1/2024.emnlp-main.1031) | 2024, EMNLP, peer-reviewed | Whether joint sample/annotator selection can reduce labeling effort while preserving diverse judgments; seven tasks from DICES, MFTC, and MHS | Simulated active learning comparing random/uncertainty sample selection and four annotator-selection strategies across three splits and model initializations | Annotation reductions ranged from negligible to about 60%; the clearest ACAL advantage over ordinary active learning occurred with DICES' large annotator pool, and no strategy dominated all metrics/tasks | Simulated rather than live annotation; subjective social NLP rather than requirements; benefits depend on task disagreement, annotation history, and a sufficiently large diverse annotator pool | Supports preserving annotator variation and avoiding a single aggregated machine label | Freeze a random, project-stratified calibration sample before any signal-enriched queue; do not extrapolate active-learning savings with zero annotators | Supports a later review-prioritization workflow, but not automated semantic approval | Implement disjoint probability-audit and diagnostic-triage queues with private signals and explicit interpretation limits | 8/10: peer-reviewed, detailed methods/data and released software; domain transfer and simulated selection limit direct applicability |

## 2026-09-09 incorporation decision: freeze probability audit before triage

Van der Meer et al. show that targeted selection can save annotations in some
settings, but also that the gains are task- and annotator-pool-dependent. Their
result cannot be used to forecast savings for requirement evaluation with no
available annotators. The transferable design principle is narrower: preserve
an outcome-independent probability sample before selecting difficult cases.

Decision: add a private, hash-bound queue freezer. It allocates at least one
calibration item per project-like stratum, records each selected item's inclusion
probability, and reads machine signals only after the calibration sample is
fixed. The disjoint diagnostic queue is balanced across strata and may use
disagreement, abstention, invalid evidence, metamorphic violations, and incomplete
traces. Signal fields never enter annotator-visible packets. Neither queue
supplies H1/H2 labels or replaces double annotation/adjudication. Search and
reading date: 2026-09-09; abstract, method, datasets, main results, convergence,
limitations, and ethical considerations reviewed.

## 2026-09-10 incorporation decision: specify the annotation hand-off before recruitment

Peng et al. make annotation requirements explicit at two levels: strategic
agreement about objectives, scope, legal constraints, tools, quality assurance
and governance; and atomic scenario rules with a trigger, context, response,
rationale and acceptance criterion. Their evaluation is preliminary. It maps
artifact fields to an automotive error catalogue but does not observe fewer
errors, stronger agreement or lower cost in a deployed annotation study.

Decision: add a fail-closed annotation-study charter that binds the frozen rubric
and private queue manifest, requires two distinct primary annotators and a
separate adjudicator, records rehearsal on excluded material, and specifies
standard, edge-case and exception handling. The candidate remains blocked until
people and governance evidence exist. Passing validates declared process evidence
only; it neither creates H1/H2 labels nor demonstrates reviewer competence.
Search and reading date: 2026-09-10; abstract, related work, artifact fields,
demonstration, error mapping, discussion, threats and limitations reviewed.

## 2026-09-08 incorporation decision: metamorphic triage is not annotation

Cho et al. directly address the oracle problem that currently blocks this project,
but their manual inspection also shows why metamorphic violations cannot become
confirmatory labels. In the accessible manuscript, 38% of inspected violations
were false positives, most often because the input transformation or semantic
output comparison did not preserve the intended relation. Repeated violations do
not solve this: transformation errors were often stable across reruns.

Decision: retain the constructed clean/defective and source-based relations as an
annotation-free diagnostic track. Use violations to prioritize the eventual human
annotation queue and to detect regressions across frozen provider configurations;
do not use them as H1/H2 ground truth, calibration labels, or feature-plane input.
Record transformation validity and output-relation validity separately whenever a
human review becomes available. Search and reading date: 2026-09-08; abstract,
method, results, discussion, flakiness analysis, and threats to validity reviewed.

## 2026-09-07 incorporation decision: artifact-addressed evidence

The [attribution research note](2026-09-07-evidence-attribution.md) records full
metadata, reading scope, limitations, and downstream design. DOI/title checks
found no earlier ALCE or AIS entry in this matrix.

| Source | Contribution | Limit on transfer | Decision | Credibility |
| --- | --- | --- | --- | --- |
| [Gao et al., ALCE, EMNLP 2023](https://doi.org/10.18653/v1/2023.emnlp-main.398) | Separates citation support/relevance from answer correctness | NLI metrics have partial-support limits; requirements are untested | Keep locator integrity separate from semantic validity; do not add an uncalibrated NLI judge | 8/10 |
| [Rashkin et al., AIS, Computational Linguistics 2023](https://doi.org/10.1162/coli_a_00486) | Human attribution framework with explicit interpretation and source-support steps | Ambiguity and imperfect reference data remain; not a requirements calibration | Report unresolved semantics separately; preserve independent-label requirements | 9/10 |
| [W3C Web Annotation Data Model, 2017](https://www.w3.org/TR/annotation-model/#selectors) | Version-sensitive span selection | A locator is not a support judgment | Bind exact UTF-8 ranges to artifact identity; no W3C-conformance claim | Normative standard, not empirical validation |

The [offline design](../superpowers/specs/2026-09-07-evidence-addressing-design.md)
responds to observed quote failures. It does not change old scoring rules,
release the locked evaluation cases, or authorize provider spending.

## 2026-09-07 incorporation decision: uncertainty without invented calibration

| Source | Year / venue / status | Question and data | Method | Main result | Limitations and threats | Thesis relevance | Experiment relevance | Product relevance | Concrete action | Credibility |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Sheng et al., *Analyzing Uncertainty of LLM-as-a-Judge: Interval Evaluations with Conformal Prediction*](https://doi.org/10.18653/v1/2025.emnlp-main.569) | 2025, EMNLP, peer-reviewed | Rating uncertainty; SummEval (1,600), DialSumm (1,400), four ROSCOE tasks (~200 each) | Three primary judges; token-logit conformal methods; ordinal adjustment; 50/50 calibration/test splits over 30 seeds | Adjustment generally improves coverage | Requires reference labels and exchangeability; task/domain transfer is limited | No annotation-free calibration claim | Keep missing-data bounds distinct from statistical intervals | Defer calibrated delegation | Document the calibration dependency; implement separate missing-stage accounting, not their algorithm | 8/10: peer-reviewed, explicit methods and appendices; no requirements evaluation |

Search and reading: 2026-09-07; abstract, Sections 3–4, limitations/ethics and
Appendix A.6 reviewed. DOI/title checked against main and the open pilot branch.
The source changes the uncertainty-claim boundary, not H1/H2 or the taxonomy.
Our independent engineering action in [temporal-warning protocol](temporal-warning-protocol.md)
retains partial-observation costs and computes deterministic completion bounds
conditional on supplied labels. It does not create human annotations or correct
systematic errors in machine labels. Existing frozen runs are not re-scored or
re-authorized automatically.

## 2026-09-06 incorporation decision

### Source-based pilot controls

[Ribeiro et al., *Beyond Accuracy: Behavioral Testing of NLP Models with
CheckList*](https://aclanthology.org/2020.acl-main.442/), ACL 2020,
DOI 10.18653/v1/2020.acl-main.442. Read the abstract, test-type method and
task/user-study results. Minimum-functionality, invariance and directional tests
expose failures hidden by aggregate scores in sentiment, duplicate-question
detection and machine comprehension. Those tasks are not requirements evaluation;
the selected capabilities and perturbation validity remain task-dependent.
Credibility: 9/10 for the peer-reviewed, explicit method and multi-task evidence;
transfer to this thesis is a design inference, not demonstrated validity.

Action: [source-based pilot protocol](source-based-pilot-protocol.md), including
matched omission controls, concise/expanded and distributed-condition invariance,
separate partial-visibility diagnostics, source-seed denominators and a frozen
pre-collection decision rule. The paper supplies no numerical acceptance cutoff
for our pilot. Private source text and oracles are not published in this matrix.

### Annotation-free boundary

With zero available human annotators, implement the bounded diagnostic track in
[annotation-free evaluation](annotation-free-evaluation.md). Constructed controls
can falsify simplistic evaluator behavior without certifying natural-language
labels. The primary hypotheses, human-label gate and feature/label separation
remain unchanged. Source search and method/results/limitations review: 2026-09-06.

## 2026-09-02 incorporation decision

AgentPro makes process supervision a closer comparator than generic
observability, but its step labels are generated using reachability of the
terminal ground-truth answer. That is useful for training an agent and
ineligible as deployable early-warning evidence in this thesis. H2 therefore
continues to use only runtime-native, pre-final T1–T3 observations; outcome-
derived process labels remain in the label plane. This strengthens the leakage
boundary without changing H1, H2, the smell taxonomy, or the pre-pilot design.

## 2026-09-03 incorporation decision

Motger et al. treat provenance, accessibility, licensing, granularity, and reuse
as first-class descriptors and warn that availability is time-dependent. The
pre-pilot intake therefore now requires an immutable source revision URL and
revision ID. This is an admission/reproducibility control only: it does not
admit any candidate, change H1/H2, or establish legal rights.


## 2026-09-04 incorporation decision

Koo et al. show that evaluator/generator dependence is a measurable validity
risk rather than a harmless implementation detail. The exploratory pre-pilot
therefore records each successful judge call as either `self` or `cross`,
publishes redacted counts and label distributions by relation, and reports
relation-specific failures. These diagnostics remain non-confirmatory and in
the label plane. They do not alter H1, H2, the smell taxonomy, or the primacy of
blinded human annotation.


## 2026-09-05 incorporation decision

Ahmed et al. provide evidence that agreement between strong models can help
screen whether an annotation task may be suitable for mixed human-LLM work.
They also report that no confidence cutoff supported replacing all humans
across their tasks. Therefore, model-model agreement in this project remains a
non-confirmatory feasibility diagnostic. It cannot establish label quality,
artifact correctness, or annotator reliability. H1/H2 continue to require the
frozen blinded human-annotation protocol; any future delegation to an LLM
requires a separate human-model calibration study defined before labels are
inspected.


## 2026-09-11: executable behavioral evidence

Problem: an incomplete requirement may cause generated code to violate a necessary condition of the intended behavior. This is a testable risk, not a claim that every smell causes a bug. The existing behavioral discovery adapter executes hidden tests and distinguishes target-condition failures, unrelated failures, crashes, timeouts and unexecuted artifacts.

The behavioral extension remains secondary/discovery-only; acceptance criteria remain the registered primary task. Before real-provider collection, freeze the complete intended behavior and the same hidden oracle for both variants, including target and non-target cases. Review oracle adequacy and mutation validity independently. Never derive the oracle solely from the defective prompt or expose it to generation or T1–T3 features. Report failed execution separately from demonstrated behavioral violations; test passage establishes only tested behavior. Preserve every repetition's code, report, identity and hash. Compare paired target-violation frequencies with project-level inference after the analysis is registered. No real-provider result or causal effect is claimed by an offline stub run.

Without annotators, executable fixtures can validate the measurement pipeline and expose concrete counterexamples to specified behavior. They do not establish that the specified oracle is correct, replace human review, or promote synthetic outcomes to H1/H2 evidence. Product use remains advisory: show the condition, failing input, expected/actual output and trace, with no automatic semantic approval.

Source revisited: Mu et al., ClarifyGPT (FSE 2024), DOI https://doi.org/10.1145/3660810; accessible author manuscript https://arxiv.org/html/2310.10996v1 (2023 version). Read method, evaluation and limitations. Ten participants evaluated clarification on two MBPP benchmarks; automated experiments use two models and four benchmarks. The manuscript reports GPT-4 Pass@1 increasing from 70.96% to 80.80% on MBPP-sanitized. Its intervention is clarification, not our controlled missing-condition treatment. Simulated feedback explicitly receives ground-truth tests (Section 5.2); importing that design into oracle-free H2 would leak terminal knowledge. Benchmark simplicity, model dependence and simulated feedback limit transfer. Credibility: 8/10, peer-reviewed publication and transparent author method, but task and version boundaries matter. Thesis: motivate behavioral consequences. Experiment: keep hidden tests outside generation and feature planes. Product: clarification is a separate intervention requiring evaluation. Action: preserve replication-specific evidence before live qualification, without changing H1/H2.

Attribution correction: the disjoint probability-audit and diagnostic queues above are this thesis's sampling decision, not a procedure evaluated by Van der Meer et al. Their study motivates attention to annotation scarcity but does not validate our queue design.

## 2026-09-12 — Oracle validity before execution

Search/read date: 2026-09-12. New entry; deduplicated by title and DOI.

| Source / evidence | Question, data and method | Finding and limitations | Thesis / experiment / product action | Credibility |
| --- | --- | --- | --- | --- |
| Barr, Harman, McMinn, Shahbaz and Yoo, *The Oracle Problem in Software Testing: A Survey*, TSE 41(5), 507–525 (2015), peer-reviewed; [DOI](https://doi.org/10.1109/TSE.2014.2372785), [author manuscript](https://philmcminn.com/publications/barr2015.pdf) | How can tests distinguish intended behavior? Survey repository of 694 publications from 1978–2012; search, classification and trend analysis. Read abstract, definitions, search method, specified-oracle challenges and conclusion. | Distinguishes partial oracles from ground truth; abstraction can omit relevant behavior or admit infeasible behavior. Traditional-testing survey, not an LLM experiment or an effect-size estimate; search coverage and age limit transfer. | Thesis: separate oracle disagreement from source-supported error. Experiment: quarantine unresolved source-contract assumptions. Product: expose oracle uncertainty before calling a behavior faulty. These are our bounded implementation decisions, not evaluated interventions in the survey. | 8/10: peer-reviewed synthesis with explicit method and formal definitions; no direct validation of this task. |

Implementation decision: `eval.discovery --mode live` now fails before corpus loading,
provider initialization or artifact creation. This temporary quarantine covers the
combined ARTA discovery runner, including its acceptance-criteria oracles; it does
not disable other qualified runners or rewrite the confirmatory protocol. There
is no environment/CLI override. Reopening needs a reviewed corpus/oracle revision,
not merely credentials or a passing synthetic control. Offline bundles explicitly
record `blocked_semantic_review` and `fixture_pipeline_check_only`.

The new GAMMA-002 regression reproduces the historical oracle's unsupported
rejection of 1001 users. This is a counterexample to the oracle interpretation,
not evidence that a real model generated a defect. All 12 original pairs and
oracle hashes remain unchanged. Source-specific review decisions remain in
[the existing audit](behavior-oracle-review-20260911.md); no approval is fabricated.

Follow-through: the [revision candidate packet](oracle-revision-candidate-v1.md)
now covers all twelve source-contract decisions. Four executable partial-oracle
candidates retain only selected obligations and mark other points unspecified.
An eight-reference sensitivity comparison loses the historical contrast in
GAMMA-002 and ERTMS-002 while retaining it in NFR-002 and PEERING-001. This is our
constructed-reference result, not a result from Barr et al. or real LLMs. It shows
why an oracle's unsupported negative expectations can determine the apparent
effect. All interpretations remain pending independent review; unknown points
are not correct negatives, and no source-derived performance claim is made.

## 2026-09-13 — Executed statements can lack effective assertions

Search/read date: 2026-09-13; deduplicated by DOI/title. Read abstract, method, results and threats.

| Source / evidence | Question, data and method | Finding and limitations | Thesis / experiment / product action | Credibility |
| --- | --- | --- | --- | --- |
| Maton, Kapfhammer and McMinn, *Where Tests Fall Short: Empirically Analyzing Oracle Gaps in Covered Code*, ESEM 2025, peer-reviewed; [DOI](https://doi.org/10.1109/ESEM64174.2025.00063), [author manuscript](https://philmcminn.com/publications/maton2025.pdf) | Which executed statements lack effective oracle checks? Thirty Java classes from six projects; three oracle-gap approaches, manual classification and PIT mutation analysis. | Coverage can coexist with oracle gaps. Results depend on selected Java classes, implementations and mutants; mutation score is an imperfect proxy for test quality. | Thesis: execution does not establish behavioral correctness. Experiment: review explicit assertions against each scored constraint; keep unspecified points unscored. Product: display the checked obligation and observed mismatch. This is a bounded application, not evidence about LLMs or our mutation's validity. | 8/10: peer-reviewed comparative method and replication artifacts; restricted sample and construct validity limit transfer. |

Action: retain the draft packet's separation of generation and review material, and require reviewers to inspect the actual input/expected-decision mapping. Passing infrastructure controls alone cannot admit these drafts. No additional coverage or mutation framework is needed for the present two Boolean decision abstractions.

## 2026-09-13 — Crash persistence is distinct from process exclusion

Search/read date: 2026-09-13; title deduplicated. Read abstract, method, results and limitations.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Pillai et al., *All File Systems Are Not Created Equal: On the Complexity of Crafting Crash-Consistent Applications*, OSDI 2014, peer-reviewed; [original paper](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-pillai.pdf) | How do persistence assumptions affect crash consistency? BOB examines six Linux file systems; ALICE examines eleven applications using workloads, invariant checkers and abstract persistence models. | Sixty crash vulnerabilities; persistence varies with filesystem/configuration. Exploration is incomplete, workloads/checkers are supplied, threaded calls are serialized and file attributes are not handled. Older systems limit transfer. | Thesis: infrastructure evidence only, no H1/H2 support. Experiment: flush the run directory and ancestor chain before runner entry, including preflight recovery; inject flush failures. Product: distinguish writer exclusion from durable recovery. Tests do not qualify actual power-loss behavior; storage qualification remains required. | 8/10: peer-reviewed, explicit method and limitations; workload/model coverage and deployment age constrain applicability. |

## 2026-09-14 — Durable completion is separate from retry

Search/read date: 2026-09-14; title deduplicated. Read abstract, design,
experimental setup, results, discussion and artifact limitations.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Zhang, Cardoza, Chen, Angel and Liu, *Fault-tolerant and Transactional Stateful Serverless Workflows*, OSDI 2020, peer-reviewed; [paper](https://www.usenix.org/system/files/osdi20-zhang_haoran.pdf), [venue page](https://www.usenix.org/conference/osdi20/presentation/zhang-haoran) | How can stateful serverless workflows tolerate worker crashes and provide transactions? Beldi atomically logs operations and re-executes unfinished functions. The prototype comprises 1,823 lines of Go and evaluates three DeathStarBench-derived applications on AWS Lambda/DynamoDB, including up to 1,000 Lambdas. | Logging plus re-execution provides the evaluated workflow semantics; at saturation the paper reports 2.4--3.3x median and 1.2--1.8x p99 latency increases versus its baseline. Results assume strongly consistent fault-tolerant storage and Beldi's runtime; three applications, cloud-specific deployment and no qualification of our filesystem limit transfer. | Thesis: infrastructure only, no H1/H2 support. Experiment: represent semantic completion separately from provider-call completion; resume only from bound immutable receipts. Product: expose recovery state and unresolved remote ambiguity. Action: add per-judge and consolidated receipts, restore judging without duplicate fixture calls, and retain fail-closed ambiguous-call handling. This is an engineering inference, not adoption of Beldi's distributed guarantee. | 8/10: peer-reviewed top systems venue, explicit protocols, implementation, evaluation and artifact; assumptions and domain differ materially from this single-host harness. |

## 2026-09-14 — Bounded crash testing of persistence points

Search/read date: 2026-09-14; title deduplicated. Read abstract, design,
bug-study construction, evaluation, discussion and limitations.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Mohan, Martinez, Ponnapalli, Raju and Chidambaram, *Finding Crash-Consistency Bugs with Bounded Black-Box Crash Testing*, OSDI 2018, peer-reviewed; [paper](https://www.usenix.org/system/files/osdi18-mohan.pdf), [venue page](https://www.usenix.org/conference/osdi18/presentation/mohan) | Can bounded black-box testing expose filesystem crash-consistency defects? The authors study 26 reported bugs across three filesystems and seven kernel versions, then combine CrashMonkey record/replay with ACE-generated workloads and persistence-point crashes. | The evaluation reproduced 24 of 26 reported bugs and found ten new bugs. Most studied bugs were reachable with at most three filesystem operations. The bound is empirical rather than exhaustive; resource-exhaustion and long-sequence defects can be missed, and filesystem-level results do not qualify an application runtime or storage deployment. | Thesis: infrastructure evidence only, no H1/H2 support. Experiment: treat report publication as a separate persistence point after provider and judge completion. Product: expose `finalizing` instead of claiming completion before reports exist. Action: inject failure during the final report commit, resume from receipts, and verify zero duplicate fixture calls. This is a bounded engineering application, not a real power-loss test. | 9/10: peer-reviewed top systems venue, explicit bug corpus, method, implementation and evaluation; bounded coverage and domain transfer remain material. |

## 2026-09-15 — Agreement is necessary but does not establish validity

Search/read date: 2026-09-15; deduplicated by DOI/title. Read the abstract,
coefficient assumptions, worked examples, annotation-task review and conclusion.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Artstein and Poesio, *Inter-Coder Agreement for Computational Linguistics*, Computational Linguistics 34(4), 555–596 (2008), peer-reviewed survey; [DOI](https://doi.org/10.1162/coli.07-034-R2), [ACL Anthology](https://aclanthology.org/J08-4004/) | Which agreement coefficients fit corpus annotation, and what assumptions do they make? Mathematical survey of observed/chance-corrected agreement, including Cohen's kappa, Scott's pi and Krippendorff's alpha, plus prior computational-linguistics annotation studies. | Reliability is a prerequisite for a defensible coding scheme, but agreement cannot establish validity because coders can share the same systematic error. Coefficients differ in chance and coder-bias assumptions; category skew and weighted distances complicate interpretation. This is a methodological survey, not an evaluation of requirements, generated code, or this rubric. | Thesis: keep human-label reliability separate from semantic validity and H1/H2. Experiment: preserve independent responses before adjudication and select/report a coefficient only after matching its assumptions to the frozen scale and missing-data pattern. Product: disagreement may prioritize review but cannot approve semantics. Action: verify exported packets and immutably bind each returned response to its exact form/receipt; do not aggregate or adjudicate in the intake step. | 9/10: peer-reviewed journal survey with explicit mathematics, assumptions and task examples; direct for annotation methodology but indirect for this domain. |

## 2026-09-16 — Generated tests are not a stable cross-variant oracle

Search/read date: 2026-09-16; new source, deduplicated by arXiv identifier.
Read abstract, method, results, discussion, threats and artifact statement.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Haroon, Khan and Gulzar, *Evaluating LLM-Based Test Generation Under Software Evolution*, arXiv:2603.23443v1 (2026), preprint; [paper](https://arxiv.org/html/2603.23443), [artifact](https://doi.org/10.5281/zenodo.18898624) | Do generated tests adapt to semantic-altering changes and remain stable under semantic-preserving changes? Mutation-driven evaluation of eight models on 22,374 Java/Python program variants; only baselines with fully passing generated suites are retained, then new suites are generated for changed programs. | Baselines average 79.2% line and 76.1% branch coverage. Under semantic-altering changes, test pass rate falls to 66.5%; 23,737 of 23,977 failing tests pass on the original while covering the changed region. Semantic-preserving changes also reduce pass rate to 79% and branch coverage to 69%. The study uses algorithmic, self-contained programs, generated code mutations and coverage/pass metrics; it does not evaluate requirements, repository E2E behavior, developer intent, or our causal treatment. Baseline success filtering, nondeterminism and possible benchmark contamination constrain interpretation. | Thesis: no direct H1/H2 support. Experiment: never regenerate the outcome oracle per clean/smelly arm; generate candidate tests from the complete canonical requirement before assignment, independently review and freeze them, then execute the identical suite on every arm. Add meaning-preserving controls and a mutation-killing admission check. Product: show executed evidence and oracle provenance; LLM judges remain diagnostic. Action: implement `repository-e2e-case/v1` admission and screen four UI/API repositories without admitting them. | 7/10: large, transparent preprint with released artifact and explicit threats, but not peer-reviewed and indirect for requirement-to-code E2E causality. |
| Wang et al., *ReCode: Robustness Evaluation of Code Generation Models*, ACL 2023 long paper, peer-reviewed; [paper](https://aclanthology.org/2023.acl-long.773/), [artifact](https://github.com/amazon-science/recode) | How robust are code generators to natural, semantics-preserving prompt and code transformations? More than 30 transformations over HumanEval, MBPP and derived function-completion tasks; CodeGen, InCoder and GPT-J are evaluated with execution-based robust pass/drop/relative metrics. Five randomized datasets per transformation are used for worst-case aggregation; human review checks semantic preservation. | Human annotators judged over 90% of perturbed prompts meaning-preserving. Models still show substantial robustness drops; syntax transformations are most disruptive. The study covers Python function completion and older model families, not repository E2E tasks, requirement smells, causal treatment isolation or current agents. Its control transformations therefore motivate a baseline for wording sensitivity, not an expected effect size for this thesis. | Thesis: separates instability under equivalent phrasing from loss caused by a defective requirement. Experiment: require a distinct, independently reviewed rewrite-control arm; bind clean, rewrite-control and smelly text hashes; hold scaffold and oracle fixed across them; interpret smelly versus complete together with rewrite-control versus complete. Product: a detector must not call every wording-sensitive output a requirement-smell defect. Action: harden `repository-e2e-case/v1` before any case is admitted. | 9/10: peer-reviewed ACL long paper with released code/data, human checks and explicit metrics; domain and model-age transfer limits remain material. |

## 2026-09-17 — Equivalent wording can change generated code and correctness

Search/read date: 2026-09-17; deduplicated by DOI/title. Read abstract,
sampling and filtering, paraphrase review, generation procedure, evaluation,
results and stated oracle limitations.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Mastropaolo et al., *On the Robustness of Code Generation Techniques: An Empirical Study on GitHub Copilot*, ICSE 2023, peer-reviewed; [DOI](https://doi.org/10.1109/ICSE48619.2023.00181), [paper](https://arxiv.org/abs/2302.00438), [replication package](https://github.com/antonio-mastropaolo/robustness-copilot) | Do semantically equivalent natural-language descriptions change Copilot output? The study selects 892 Java methods from 33 repositories after build, JUnit, JaCoCo and at-least-75%-statement-coverage filters. It creates manual, PEGASUS and translation-pivot paraphrases, independently reviews automated paraphrases with two authors plus adjudication, invokes Copilot with full and truncated file context, and evaluates syntax, tests and code similarity. | Equivalent descriptions changed recommendations in about 46% of cases; the paper reports that correctness can change in about 28%. Only about 13% of the studied generations passed all associated tests. Tests remain partial oracles: the authors show behaviorally different methods that both pass, and high coverage does not establish semantic completeness. The sample is Java-method generation with an older Copilot version, not repository-level UI tasks or controlled requirement defects. | Thesis: wording sensitivity is a competing explanation, not evidence that a smell caused a defect. Experiment: retain the independently reviewed rewrite-control arm and one frozen executable oracle across complete, rewrite-control and smelly variants; never use output difference or LLM judgment alone as the label. Product: report executed behavioral obligations and distinguish wording instability from a missing-condition diagnosis. Action: keep TodoMVC's same-session Escape assertion frozen and require mutant-kill plus independent oracle review before admission. | 9/10: peer-reviewed ICSE paper with a released replication package, explicit sampling, human semantic checks and executable evaluation; partial-oracle, model-age and task-transfer limitations are material. |


## 2026-09-18 — Mutation kill qualifies an oracle, not a causal claim

Search/read date: 2026-09-18; new source, deduplicated by DOI/title. Read
the abstract, literature-repository method, mutation process, empirical trends,
practical limitations and conclusions.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Jia and Harman, *An Analysis and Survey of the Development of Mutation Testing*, IEEE Transactions on Software Engineering 37(5), 649–678 (2011), peer-reviewed; [DOI](https://doi.org/10.1109/TSE.2010.62), [author technical report](https://mutationtesting.uni.lu/TR-09-06.pdf) | How did mutation testing develop, what evidence and tools existed, and what limits practical use? The survey assembled more than 350 English-language publications from 1977–2009 by searching major publishers, following references and asking cited authors to check citations; it analyzes theory, cost reduction, tools, applications and empirical subjects. | Mutation analysis assesses a test set by executing seeded faults and observing whether behavior differs. The field showed increasing practical maturity, but equivalent mutants, human-oracle effort and computational cost remain material. Many empirical subjects were small laboratory programs, and some large-program studies used only a few operators. The paper predates modern browser applications and LLM code generation. | Thesis: no direct support for H1/H2. Experiment: retain gold-pass plus a targeted mutant-kill as an admission check for the frozen E2E oracle, while treating one killed mutant only as evidence that this specific observable obligation is exercised. Do not infer corpus validity, smell causality or external validity from mutation kill. Product: expose the seeded fault, unchanged oracle and execution receipt rather than a bare score. Action: require each gold/mutant arm to rebuild from its current source before the identical browser command runs. | 9/10: peer-reviewed TSE survey with an explicit search repository and broad technical synthesis; strong for mutation-testing method, but old and indirect for repository-level LLM experiments. |

## 2026-09-19 — Mutant coupling is substantial but incomplete

Search/read date: 2026-09-19; new source, deduplicated by DOI/title. Read the
abstract, study design, subjects, test-generation and coverage controls,
results, threats to validity and conclusion.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Just et al., *Are Mutants a Valid Substitute for Real Faults in Software Testing?*, FSE 2014, peer-reviewed; [DOI](https://doi.org/10.1145/2635868.2635929), [author paper](https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf) | Do mutation scores predict real-fault detection and are real faults coupled to mutants? The study uses 357 real faults from five open-source Java programs (321 KLOC), 230,000 mutants, developer-written tests and 35,141 automatically generated suites while controlling for code coverage. | Mutation score correlates significantly with real-fault detection and more strongly than statement coverage. Mutants couple to 73% of real faults; 10% require stronger or new operators, while 17% are not coupled to any studied mutant. The subjects are Java programs and 2014 mutation operators, not browser applications, repository agents or requirement-smell treatments. | Thesis: no direct support for H1/H2. Experiment: retain targeted mutant-kill as an oracle-sensitivity admission check, but require actual clean/rewrite-control/smelly generated outputs under the same frozen oracle for causal evidence. A killed mutant must never become a scientific label. Product: present mutation evidence as diagnostic coverage, not semantic approval. Action: preserve TodoMVC's successful rehearsal while keeping independent mapping, manipulation, oracle and rights reviews blocking. | 9/10: peer-reviewed FSE study with a large controlled empirical design and transparent threats; strong for mutant/real-fault coupling, but indirect for browser E2E and LLM-generated code. |
| [van der Lee et al., *Best practices for the human evaluation of automatically generated text*](https://doi.org/10.18653/v1/W19-8643) | 2019, INLG, peer-reviewed proceedings | How human evaluation was conducted in 2018 NLG research and which practices improve consistency; 51 INLG and 38 ACL papers were reviewed | Bibliometric snapshot plus literature-grounded recommendations covering criteria, participants, design, agreement and analysis | Reporting was sparse: among papers with human evaluation, 55% reported participant count, 18% demographics, 12.5% inter-annotator agreement and 12.5% design details such as order or randomization; the authors recommend task-specific criteria, transparent participant reporting, pilots and analysis of disagreement | The sample is NLG-specific, mostly intrinsic evaluation and observational; recommendations are not causal validation of this thesis, repository E2E review or a four-role design | Supports keeping human semantic review explicit and criterion-specific without treating reviewer judgments as automatic labels | Give each repository reviewer only role-relevant evidence; require prior-exposure declaration, rationale and limitations; pilot the packet workflow before distribution. Do not infer that four identifiers prove expertise or sufficient sample size | Supports an auditable review workflow but not automated approval | Implement role-isolated, hash-bound mapping, manipulation, oracle and rights packets and keep reviewer competence/governance as human gates | 8/10: peer-reviewed venue, transparent sample and literature basis with explicit scope; strong evaluation guidance but indirect to requirements-to-code causality and not an experimental validation of these controls |


## 2026-09-21 — Complete, version-bound computational evidence

Search/read date: 2026-09-21; new source, deduplicated by DOI/title. Read the
publication type, motivation, all ten rules, examples, practical trade-offs and
scope limitations.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| [Sandve et al., *Ten Simple Rules for Reproducible Computational Research*](https://doi.org/10.1371/journal.pcbi.1003285) | 2013, PLOS Computational Biology editorial. The authors synthesize practical reproducibility guidance for computational analyses: record the full executable workflow, exact program versions and parameters; version custom scripts; preserve intermediate and raw results; record randomness; and link claims to underlying evidence. | The paper argues that these habits make self- and peer-reproduction practical and identifies time/cost trade-offs. It is methodological guidance, not an empirical comparison, security standard or validation of this experiment; examples come primarily from computational biology. | Thesis: supports traceable claim-to-evidence custody but does not support H1/H2. Experiment: fail closed when the TodoMVC inventory contains unrecorded links or special files, bind raw responses and mutable outcomes to private durable files, and keep exact code/image/version bindings. Product: prefer inspectable receipts over summary-only scores. Action: harden the future collector without rewriting retained PR #60 evidence. | 7/10: reputable peer-reviewed journal venue and transparent, actionable scope, but an editorial without an empirical effectiveness study and indirect to LLM repository experiments. |

## 2026-09-22 — Generator/judge overlap requires a scoped sensitivity

Search/read date: 2026-09-22; new source, deduplicated by DOI/title. Read the
abstract, datasets/models, pairwise and individual measurements, results,
confounder controls, discussion and stated limitations.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Panickssery, Bowman and Feng, *LLM Evaluators Recognize and Favor Their Own Generations*, NeurIPS 2024 main conference, peer-reviewed; [proceedings and DOI](https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract-Conference.html), [paper](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf) | Can self-recognition contribute to an evaluator preferring its own output? The study samples 1,000 articles from each of XSUM and CNN/DailyMail, generates summaries with GPT-4, GPT-3.5 and Llama 2, and measures pairwise/individual self-recognition and preference. Fine-tuning and unrelated control tasks vary self-recognition to test correlation and alternative explanations. | The three models show nontrivial self-recognition and self-preference; GPT-4 reaches 73.5% self-recognition in one reported comparison, and self-recognition strength correlates with self-preference after fine-tuning. The authors present evidence rather than definitive causal validation. The task is summarization with older model families; generation quality is not fully ground-truth controlled, example-level causality is unresolved, and transfer to source-obligation classification is untested. | Thesis: no H1/H2 support. Experiment: retain every raw judge vote and the frozen three-judge primary analysis. Preserve the prespecified Astra/Terra-only sensitivity, but add a clearly supplementary generator-specific diagnostic that excludes a judge only for artifacts generated by the same model. For Luna, retain the 3/3 primary label; for Sol, require Astra/Terra agreement. Product: disclose model-role overlap rather than presenting panel consensus as independent human validation. | 9/10: peer-reviewed NeurIPS main-track paper with explicit datasets, model roles, controlled fine-tuning and released code; strong evidence for a plausible bias, but task/model transfer and causal limitations are material. |

## 2026-09-23 — GUI oracle state must match the observation goal

Search/read date: 2026-09-23; new source, deduplicated by title. Read the
abstract, oracle model, experiment, results, threats and conclusion.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Memon, Banerjee and Nagarajan, *What Test Oracle Should I Use for Effective GUI Testing?*, ASE 2003, peer-reviewed; [author manuscript](https://www.cs.umd.edu/~atif/pubs/MemonASE2003.pdf) | How do GUI oracle information and comparison procedure affect fault detection and cost? The study defines 11 oracle types, seeds 100 faulty versions for each of four GUI systems, and executes 600 tests per version and oracle type, reporting 660,000 runs per subject system. | More detailed GUI state and stronger procedures generally detect faults earlier and with fewer tests, at greater storage and execution cost. The study uses seeded faults, four older desktop GUI systems and platform-specific state extraction; some faults may not manifest through the GUI, and timing varies. It does not evaluate web applications, LLM code generation or requirement smells. | Thesis: no H1/H2 support. Experiment: align oracle information with the user-level outcome rather than DOM existence. A restored but hidden todo cannot satisfy browser-visible persistence; preserve a separate unknown target when the prerequisite is unavailable. Product: show the exact visible state and event at which a violation was observed. Action: add a hidden-restoration mutant, require visible row/identity, and requalify the changed oracle bytes before admission. | 8/10: peer-reviewed ASE empirical study with explicit oracle taxonomy, four systems and large repeated execution; seeded faults, age and desktop-to-web transfer limit applicability. |

## 2026-09-24 — E2E assertions need explicit GUI identities and state relations

Search/read date: 2026-09-24; new source, deduplicated by DOI/title. Read the
abstract, approach, benchmark construction, test-script method, experiments,
results, data-availability statement, discussion and threats.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Teoh et al., *WebTestPilot: Agentic End-to-End Web Testing against Natural Language Specification by Inferring Oracles with Symbolized GUI Elements*, PACMSE 3 / FSE 2026, peer-reviewed; [DOI](https://doi.org/10.1145/3797115), [paper](https://arxiv.org/html/2602.11724v2), [artifact](https://github.com/code-philia/WebTestPilot) | Can a neurosymbolic agent derive reliable E2E actions and assertions from natural-language requirements? The authors package four mature web applications, curate 100 requirements from documentation plus CRUD extrapolation, implement sequential Playwright ground-truth assertions, and inject one reproducible bug per requirement. Bug categories come from open coding a 10% random sample of 2,043 closed issues by two authors with adjudication. Three agent baselines are compared; robustness varies requirement wording and model scale. | WebTestPilot reports 99% task completion and 96% precision/recall for injected-bug detection, plus 39/40 widget re-identifications under selected UI changes. Dropout, restyling and summarization reduce task completion for several models. Ground truth can underestimate alternative valid paths; the benchmark contains seeded JavaScript faults and partially extrapolated requirements, and four applications cannot establish broad external validity. The industrial case reports eight discovered bugs but does not provide a controlled false-negative denominator. It does not study requirement smells, generated implementations or causal clean/rewrite/smelly pairs. | Thesis: supports the feasibility of requirement-relative, user-interface evidence but not H1/H2. Experiment: keep independent frozen assertions as the label plane; bind each GUI role to an explicit identity and evaluate temporal pre/postconditions rather than raw DOM existence. Do not replace the oracle with the generator or an LLM judge. Product: symbolized state and dependency traces are a plausible diagnostic interface, still requiring human validation. Action: define the Mark all master as the exact visible `#toggle-all`, treat hidden/removed state consistently at the user-visible endpoint, add replacement/duplicate controls and version the changed report schema. | 9/10: peer-reviewed FSE/PACMSE study with explicit benchmark construction, multiple baselines, robustness analysis and released code/data; seeded bugs, curated requirements and limited application diversity remain material transfer threats. |

## 2026-09-25 — Repository holdout and benchmark validity

Search/read date: 2026-09-25. New sources, deduplicated by title; read the
abstract, construction, evaluation, limitations and, for Verified, annotation
rubric summary and results. Neither source supplies H1/H2 evidence.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Jimenez et al., *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*, ICLR 2024, peer-reviewed; [conference paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/edac78c3e300629acfe6cbe9ca88fb84-Paper-Conference.pdf) | How do language models resolve repository-level issues? Construct 2,294 issue/PR/test instances from 12 Python repositories using fail-to-pass execution filtering; evaluate generated patches against associated tests. SWE-Llama training examples come from 37 repositories disjoint from the evaluation repositories. | The original best evaluated setup resolved 1.96% of cases. The authors explicitly limit transfer beyond Python and state that execution-only tests do not guarantee reliable or comprehensive solutions; later model performance should not be inferred from the historical baseline. Disjoint training repositories reduce one measured contamination route but cannot establish absence of pretrained-model exposure. | Thesis: repository-level benchmark context, not causal evidence about requirement smells or temporal provenance. Experiment: a project-disjoint partition must remain disjoint when a frozen manifest is **applied**, not only when constructed; enforce project and source-intent exclusivity, unique rows and the recorded assignment hash at the H2 input boundary. This code safeguard follows from the study design's grouping invariant, not from an estimated effect in SWE-bench. Product: benchmark pass rate alone is not proof of correct requirement preservation. | 9/10: reviewed ICLR paper with large publicly specified construction, released data/code and explicit limitations; Python-only and test-oracle validity constrain transfer. |
| OpenAI, *Introducing SWE-bench Verified*, 2024 (updated 2025), first-party technical report, **not peer-reviewed**; [report](https://openai.com/index/introducing-swe-bench-verified/) | How many apparently runnable tasks have underspecified issues or unfair tests? 93 developers screened 1,699 sampled SWE-bench tasks for specification/test quality, with three annotations per task and a conservative maximum-severity filter; 500 tasks form the released subset. | 38.3% of sampled tasks were flagged for underspecification and 61.1% for unfair tests; 68.3% were filtered for these or other issues. The conservative filter may exclude valid tasks; sampling, evaluator criteria and studied Python repositories limit generalization. These are not prevalence rates for this thesis's corpus. | Thesis: a passing repository test is not automatically a valid requirement label. Experiment: preserve independent mapping/oracle review before case admission; treat a test that encodes inaccessible requirements as a validity threat. Product: show inspectable specification-to-oracle evidence and abstain where mapping is uncertain. Action: retain current human gates rather than converting executable qualification into a scientific label. | 7/10: transparent first-party methodology, sizable professional-annotator sample and released annotations, but not peer-reviewed and the filtering is intentionally conservative. |

## 2026-09-26 — Degenerate project-bootstrap draws must fail closed

Search/read date: 2026-09-26; new source, deduplicated by DOI/title. Read the
abstract, cluster-bootstrap choices, few-cluster failure modes, Monte Carlo
design and results, applications, limitations and appendices.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Cameron, Gelbach and Miller, *Bootstrap-Based Improvements for Inference with Clustered Errors*, Review of Economics and Statistics 90(3), 2008, peer-reviewed; [DOI](https://doi.org/10.1162/rest.90.3.414), [author-accessible paper](https://www.nber.org/papers/t0344) | Which cluster-resampling and test procedures improve finite-sample inference when observations are dependent within clusters? The paper develops pairs, residual and wild cluster bootstraps, evaluates them with Monte Carlo experiments including designs with as few as five clusters, and reanalyzes two empirical settings. | Cluster-aware bootstrap-t variants reduce over-rejection in several studied linear-regression designs. The authors also show that few clusters yield a finite, nonsmooth bootstrap distribution and that pairs-cluster pseudo-samples can make a binary, cluster-invariant estimand inestimable. Results concern OLS/Wald tests, not PR-AUC, rare labels, repository agents or this exact percentile interval; performance depends on the resampling statistic and design. | Thesis: no H1/H2 evidence. Experiment: keep project-level resampling, but do not turn a one-class pseudo-sample into a numerical PR-AUC delta. Count every attempted draw and expose effective and degenerate counts/rates. Because this source does not establish coverage for a PR-AUC percentile interval conditioned on estimable draws, bootstrap support capable of producing a one-class resample makes the analysis descriptive-only; conditional endpoints remain diagnostics. The deterministic support check prevents seed or draw count from changing inferential validity. The precision simulation applies the same rule and divides power by all planned simulations. The frozen maximum degeneracy rate remains a design-health threshold, not a coverage guarantee. Product: none beyond honest uncertainty reporting. Action: harden `clustered_pr_auc_delta`, the precision simulation and the claim gate before any confirmatory freeze. | 9/10: peer-reviewed methods paper with explicit algorithms, Monte Carlo evidence and empirical replications; highly credible for clustered-inference failure modes, though transfer from linear-model tests to a PR-AUC difference is methodological rather than directly validated. |


## 2026-09-30 — Checkpoint provenance and the downstream-code novelty boundary

Search/read date: 2026-09-30. Both sources are new to this matrix (DOI/title
checked). Read the requirements paper's abstract, method, results and threats.
For leakage, verified the published abstract and read the accessible 2022
manuscript and authors' case-study account; these are not identical versions.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Kapoor and Narayanan, *Leakage and the reproducibility crisis in machine-learning-based science*, Patterns 4(9), 100804, 2023, peer-reviewed; [DOI](https://doi.org/10.1016/j.patter.2023.100804), [author account](https://reproducible.cs.princeton.edu/), [2022 manuscript](https://arxiv.org/abs/2207.07048) | What leakage mechanisms undermine predictive claims? Cross-field review, eight-part taxonomy, and reanalysis of four civil-war prediction studies. Method details were read in the accessible author materials, not an accessible final publisher PDF. | Correcting leakage removes the claimed machine-learning advantage in the reanalyses. The examples do not estimate leakage prevalence or effects in agent traces; disclosure cannot guarantee valid experiments. | Thesis: motivates auditable prediction-time information boundaries, not H2 support. Experiment: ensure each manifest checkpoint names the first non-Tier-B observation actually selected by the extractor; test later-event and label-plane rebinding. Product: distinguish invalid provenance from semantic loss. Action: align manifest construction and strict validation, without changing frozen evidence or feature values. This source motivates the audit; local regressions establish the specific defect. | 8/10: peer-reviewed taxonomy with reproducible case analyses; indirect domain transfer and manuscript/final-version differences limit application. |
| Villamizar et al., *On the Impact of Requirement Smells in LLM-Based Code Generation*, 2026, **preprint**, no peer-reviewed venue verified; [DOI](https://doi.org/10.48550/arXiv.2609.29208), [full text v1](https://arxiv.org/html/2609.29208v1) | Do smells affect generated-code quality? 74 requirements from four Java games, GPT-4o and DeepSeek-V3, five runs per condition; manipulated smell densities/categories, fixed skeletons and requirement-level unit tests. | Descriptive decreases vary by setting; density correlations and category associations are not significant after Bonferroni correction. Small game projects, injected smells, skeleton/test dependence and possible model familiarity limit transfer. Nonsignificance does not establish equivalence. | Thesis: direct neighboring work on downstream code, not a test of T1–T3 early warning or acceptance-criterion loss. Experiment: retain acceptance criteria as the primary task and distinguish controlled smell injection from historical defects. Product: no demonstrated customer value. Action: avoid claiming that studying smells and generated code is itself novel; position the contribution around condition-level loss and incremental pre-final provenance. Any primary-endpoint change requires an explicit methodological decision. | 7/10: transparent methods and linked replication materials, directly relevant; unreviewed preprint with four small applications and limited statistical evidence. |

Implementation outcome: six T1/T2/T3 regressions first reproduced invalid source
bindings, then passed after the manifest fix. Two isolated offline mutations
(removing the first-observation guard; admitting Tier B during selection) were
killed by the corresponding regressions. This qualifies these checks only:
it is not evidence of empirical leakage, H1/H2 performance, or corpus validity.
The existing first-observation policy is preserved. A different checkpoint
aggregation policy would require coordinated extractor/manifest changes and
an explicit protocol decision, not a silent reinterpretation of old traces.

## 2026-09-28: A passing repository test is bounded evidence

Search/read date: 2026-09-28; new source, deduplicated by DOI/title. Read the
abstract, patch and differential-testing methods, empirical results, manual
inspection procedure, discussion and threats to validity.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Wang, Pradel and Liu, *Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study*, ICSE 2026 research track, peer-reviewed; [DOI](https://doi.org/10.1145/3744916.3764576), [author paper](https://arxiv.org/html/2503.15223v2) | How often do test-passing repository patches remain behaviorally divergent or incorrect? Study 877 plausible patches from three issue-solving tools on SWE-bench Verified; rerun all developer tests, use PatchDiff to generate tests comparing candidate and developer patches, then manually inspect a sample of suspicious patches. | 7.8% of plausible patches fail the full developer test suite; 29.6% show a PatchDiff-detected behavioral divergence. In the manually inspected suspicious sample, 28.6% of behaviorally divergent patches were judged certainly incorrect. Divergence alone does not imply an error: unspecified behavior may permit multiple valid implementations. Manual review covers a sample, PatchDiff has detection limits, generated tests and the developer patch are imperfect references, and the study concerns Python issue repair rather than requirement omissions or browser E2E. | Thesis: supports caution about treating a passing executable check as complete requirement satisfaction, but does not establish H1/H2. Experiment: retain per-constraint browser target outcomes, unknowns and independent mapping/oracle review; do not convert a gold pass, mutant kill, or absent target failure into a global correctness label. The source reinforces the existing endpoint decision gate without changing the frozen estimand or exploratory counts. Product: show the exact checked condition and evidence boundary rather than a generic “correct” badge. Action: record this oracle-coverage threat in the canonical matrix and carry it into the human endpoint decision; no new benchmark or provider run follows from this paper alone. | 8/10: peer-reviewed ICSE empirical study with 877 patches, explicit methods and public paper; relevant to repository-agent evaluation, but manual subsampling, differential-test limits and uncertain oracle equivalence constrain transfer. |

## 2026-09-30 — Search log: candidates not yet read (not matrix entries)

Search date: 2026-09-30. The cloud session's network egress blocked arxiv.org,
doi.org, ACM, OpenReview, W3C and OpenTelemetry hosts, so only search-result
snippets were available. Under this matrix's policy (abstract plus method,
results and limitations must be read), none of the items below is a matrix entry,
has a credibility score, or supports any claim. All are preprints or unverified
venues. arXiv 2609.29208 is excluded: it was read and entered above the same day. Next action: read the rest from an unrestricted session, then classify.

| Candidate (preprint unless noted) | Why it may matter | Intended check |
| --- | --- | --- |
| arXiv 2603.26233, *Ask or Assume? Uncertainty-Aware Clarification-Seeking in Coding Agents* | Underspecified SWE-bench Verified variants; state-history underspecification detection | Relevance to optional RQ3 and to B0 operational signals |
| arXiv 2603.00187, *ClarEval*; arXiv 2608.09072, *SWE-RPG* | Ambiguity taxonomies (missing goal/premise/terminology) for code agents | Compare taxonomy with the smell/condition-loss separation |
| arXiv 2603.24755, *SlopCodeBench* | Degradation over iterative checkpoints | Possible multi-step analogue of T1–T4 |
| arXiv 2607.01980, *Epic-Organized vs. Requirement-Aligned Gherkin* | LLM acceptance-criteria generation quality | Rubric and rater-agreement design for the primary task |

Resolution (2026-10-01): all five candidates above were read from an unrestricted
session; see the next section. This log is kept as history.

## 2026-10-01 — Clarification, stage attribution and rater-scale evidence

Search/read date: 2026-10-01. Candidates came from the 2026-09-30 log; each was
deduplicated by arXiv ID/title. Read the abstract and the accessible full text
(method, results, limitations) via arXiv HTML. None is peer-review verified
except where stated; none supports a confirmatory H1/H2 claim.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | ---: |
| Li et al., *ClarEval*, arXiv 2603.00187, 2026, **preprint**; [arXiv](https://arxiv.org/abs/2603.00187), [code](https://github.com/JialinLi13/ClarEval) | Can agents elicit missing information? GPT-4o injects three ambiguity types (missing goal, missing premise, ambiguous terminology) into code tasks; three senior engineers review (Fleiss κ 0.82, about 12% discarded/rewritten); rule-based user simulator (96.5% agreement with an LLM judge on 200 turns); 11 agents. | Single-turn and multi-turn clarification skill correlate weakly (r = 0.32); ambiguous terminology is hardest (GPT-4o Pass@1 6.71% vs 9.76% and 10.37%). Synthetic injection by an LLM; small human validation; no link shown to real-development outcomes. | Thesis: injected ambiguity is a *smell* manipulation, not a measure of lost testable conditions; confirms the need to keep smell family and constraint loss separate. Experiment: reuse the idea of reviewer-filtered injection with agreement reporting for clean/defective pair construction. Product: clarification is a different workflow from post-hoc loss detection. Action: incorporated into the recoverability audit as a rationale for independent manipulation review, without adopting its taxonomy as validated labels. | 5/10: transparent code, reviewed injection, but unreviewed preprint and synthetic tasks. |
| Edwards and Schuster, *Ask or Assume? Uncertainty-Aware Clarification-Seeking in Coding Agents*, arXiv 2603.26233v3, 2026, **preprint**; [arXiv](https://arxiv.org/abs/2603.26233), [code](https://github.com/nedwards99/ask-or-assume) | Can agents decide when to ask? Underspecified SWE-bench Verified variants from prior work (GPT-4o summaries); an intent agent monitors state history; Full/Hidden/Interactive baselines; two models. | UA-Multi resolves 69.40% vs 61.2–61.6% single-agent and 70.8–72.8% fully specified; queries rise with difficulty. Only a 10-task manual spot-check of the variants (5 essential, 5 recoverable); user simulator is an LLM; cost about $3.50/task for one model. | Experiment: provides a conceptual comparator for underspecification monitoring, not an admitted B0 baseline; its semantic history access and clarification intervention require a matched-information and cost audit; the same 10-task check shows removed detail is not always load-bearing, supporting per-constraint labels rather than treating every omission as a defect. Product: cost per task is a deployment constraint. Action: incorporated into the context-recoverability audit; no B0 feature or protocol change. | 4/10: relevant design, but preprint, weak dataset validation, LLM-simulated user. |
| *SWE-RPG*, arXiv 2608.09072, 2026, **preprint**; [arXiv](https://arxiv.org/abs/2608.09072) | Where do agent trajectories diverge? 163 tasks, 31 repositories; ground-truth clarification and planning references from interviews with ten engineers, LLM synthesis and review by two authors; LLM judge assigns the earliest deviating stage; three agents, six backends. | Resolve rate 31.5%; requirement-clarification failures 24.5–46.0%. Similar resolve rates hide different bottlenecks (40.5% vs 39.3% resolved, 26.4% vs 40.5% requirement failures). Judge agreed with humans on 96% of 50 coverage items and 92% of 50 stage labels. Python/Java only; LLM-built references; agreement sample small. | Thesis: a close stage-attribution comparator among the sources reviewed. Its information-point references and full-trajectory coverage overlap the motivation; the testable distinction is prospective pre-T4 predictive value under matched information boundaries, not an asserted absence of fine-grained references. Experiment: propose, subject to human approval, an earliest-loss-stage descriptor as a *secondary* readout; its judge-agreement sample is too small to adopt as a label source. Action: incorporated into the audit discussion as a retrospective comparator; novelty remains to be demonstrated empirically. | 5/10: directly on topic with numbers, but unreviewed and judge-dependent. |
| *SlopCodeBench*, arXiv 2603.24755v2, 2026, **preprint**; [arXiv](https://arxiv.org/abs/2603.24755) | Does quality degrade across iterative extensions? 36 problems, 196 checkpoints, 15 agents, 473 human repositories as reference. | Best agent passes 14.8% of checkpoints; erosion rises in 77% and verbosity in 75.5% of trajectories; quality prompts lower initial but not iterative degradation. Measures structure, not requirement retention. | Thesis/product: shows degradation can accumulate while checkpoints pass; a code-quality, not requirement-loss, construct. Experiment: no change. Action: context only. | 5/10: open benchmark, wide agent coverage, wrong construct for H1/H2. |
| *Epic-Organized vs. Requirement-Aligned Gherkin*, SEET 2026 (Springer proceedings per the preprint), arXiv 2607.01980; [arXiv](https://arxiv.org/abs/2607.01980) | Does epic-level organization improve LLM acceptance-criteria quality? 107 requirements from four PURE documents; one gpt-4o-mini run; TF-IDF and embedding coverage; four blinded researchers, pre-registered. | Semantic coverage 94.3% vs 92.9%; expert ratings favour epic-organized (completeness 4.31 vs 3.50). Fleiss κ between −0.08 and 0.03 despite preferences, attributed to scale-usage differences; coverage embeddings come from the generating provider family; single run. | Experiment: the authors recommend complementary lexical and semantic measures and report scale-use disagreements; this does not validate our ordinal alpha or 0.70 threshold. Independent constraint labels remain necessary. Action taken: regression test `test_scale_offset_is_judged_by_declared_measurement_level` shows a one-step offset yields negative nominal alpha but ordinal alpha at or above 0.70, so the rubric must declare its level beforehand. | 5/10: peer-reviewed venue claimed by the authors but not independently verified here; pre-registered and candid, tiny sample. |

Tension to record: none of these sources contradicts a current decision. The
SWE-RPG stage-attribution framing is close to the thesis motivation, so related
work must state that it localizes failures after the fact from references, whereas
T1–T3 provenance targets constraint loss before the final artifact. Whether to add
earliest-loss-stage as a secondary readout is a human decision.

## 2026-10-01 — SMT checking is a bounded auxiliary control

Search/read date: 2026-10-01; new source, deduplicated by DOI/title. Read the
abstract, method, data construction, four research questions, results, threats
and conclusion.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | ---: |
| Chen, Babikian, Feng, Varró and Mussbacher, *LLM-based Satisfiability Checking of String Requirements by Consistent Data and Checker Generation*, IEEE RE 2025, peer-reviewed; [DOI](https://doi.org/10.1109/RE63999.2025.00030), [author manuscript](https://arxiv.org/html/2506.16639) | Can LLM-generated data and Python/SMT checkers decide consistency for natural-language string requirements? The study builds 340 manually formalized requirement sets across 12 string-constraint categories (283 satisfiable, 57 unsatisfiable), evaluates four LLMs, and compares direct generation, hybrid checking and feedback-enhanced variants against manually defined ground truth. | Hybrid generation plus valid-formula feedback substantially improves generated-string validity and unsatisfiable-case detection; the best end-to-end F1 remains below the ground-truth-checker upper bound. A generated example and a generated checker can agree while both are wrong. The corpus is imbalanced, manually constructed from programming exercises, limited to string constraints, uses differing temperatures, and is not industrial scale. | Thesis: no H1/H2 evidence and no basis for equating satisfiability with requirement quality. Experiment: an SMT checker may become a secondary control only for constraints explicitly marked formalizable; it must remain outside the label plane and cannot replace the independent executable oracle or human mapping. Product: a structured contradiction warning could be useful for exact string constraints, with abstention elsewhere. Action: record a future feasibility slice rather than add SMT to the confirmatory protocol now. | 9/10: peer-reviewed IEEE RE research paper with explicit ground truth, four models, artifacts and detailed threats; strong within a narrow formal domain, but indirect for requirement smells, repository agents and temporal provenance. |

Implementation outcome: the primary human-agreement policy is now bound to
`rubric-v3`. It explicitly freezes ordinal Krippendorff alpha, label order,
bootstrap configuration and decision thresholds. The analysis entry point
validates that policy before reading labels, and the rubric loader rejects a
missing level, a nominal policy carrying an ordinal order, or an order that
does not exactly match the non-missing labels. This prevents the nominal versus
ordinal choice from being made after the observed agreement is known. It does
not establish annotator reliability; actual independent annotations remain a
human dependency.

## 2026-10-01 — Incorporation and outcome audit

Re-read the five author manuscripts above (ClarEval v1, Ask or Assume v3,
SWE-RPG v1, SlopCodeBench v2 and Gherkin v1), including methods and relevant
limitations. Credibility ratings remain provisional and unchanged. Corrected
the automatic B0 analogy, categorical novelty claim and overinterpretation
of Gherkin agreement/coverage findings. The [E2E recoverability audit](2026-10-01-e2e-recoverability-audit.md) incorporates all five into concrete interpretation
and review decisions, with public-record accounting and limits of verification.
No source is counted twice and no existing outcome is reclassified.

## 2026-10-02 — Structure-only trace monitors as an operational comparator

Search/read date: 2026-10-02 (web search plus arXiv HTML full text). Both items are
new (deduplicated by arXiv ID/title against this matrix). Abstract, method, data,
results and stated limitations were read. Both are **preprints**; neither supports
a confirmatory H1/H2 claim.

| Reference / evidence | Question, sample and method | Result / limitations | Thesis / experiment / product relevance and action | Credibility |
| --- | --- | --- | --- | ---: |
| **Historical v1 assessment; revised-version update: 2026-12-14 below.** *Automata from Agent Traces: Failure and Next-Step Prediction*, arXiv 2608.23670v1, 2026, **preprint at the original reading date**; [arXiv](https://arxiv.org/abs/2608.23670) | Can finite-state machines extracted from agent traces predict failure and next steps? 12 public benchmarks over 8 domains; 2,000 SWE-agent traces; deterministic prefix-tree/right-congruence construction; gradient-boosted failure classifier; prefix monitor. | Full-trace failure AUROC 0.799 on SWE-agent (up to 0.941 on tau2-bench telecom) differs from prefix-monitor rank-AUROC 0.66 near 25% completion. Retrospective trace replay simulates stopping near 32%; it does not establish a live intervention benefit. High failure prevalence makes F1 alone misleading. Splits are random 80/20 by trace with no task/repo stratification reported; the activity-extraction function is dataset-specific; no requirement or task semantics. | Thesis/experiment: shows that a semantics-free process-structure monitor can already rank failing runs before the end, so B0 (static + operational) must not be assumed weak; any B3 gain has to be shown over a strong structure-only operational feature set, with project-level splits (their trace-level split does not establish unseen-project generalization and risks shared-project regularities). Product: a cheap generic trace monitor is the obvious alternative to explaining *which* requirement condition was lost. Action: add a "structure-only trace monitor" as an optional operational ablation (see `temporal-warning-protocol.md`); no change to B0/B3 definitions. | 5/10: transparent method and many datasets, but preprint, trace-level split, outcome = task failure rather than constraint loss. |
| Li et al., *CodeTracer: Towards Traceable Agent States*, arXiv 2604.11641v3, 2026, **preprint**; [arXiv](https://arxiv.org/abs/2604.11641) | Can failure onset be localized in long code-agent trajectories? CodeTraceBench: 4,354 annotated trajectories (3,326 after filtering) from 5 benchmarks, 5 backbones, 4 agent frameworks; tree-indexed traces and backward tracing from failing tests; reflective replay of diagnoses into failed runs. | Step-level macro F1 about 46-48% vs 16-19% for bare LLM; replay improves Pass@1 with matched replay budgets, but diagnosis tokens are additional expenditure. Labels by the authors only, Cohen kappa 0.73 on a 15% double-annotated subset; error taxonomy is environment/dependency/localization/hypothesis/verification/looping, not requirement conditions; offline matched budgets. | Thesis: another *post hoc* earliest-failure localizer working backward from test failure; it reinforces the SWE-RPG framing already recorded (retrospective attribution vs prospective pre-T4 lineage) and adds no requirement-loss construct. Experiment: its agreement level (0.73, single annotation team) is a reminder that stage labels need blind double annotation; no change. Product: tree-indexed trace normalization across frameworks is the integration cost our adapter layer will also face; context only. | 5/10: large, open-ended benchmark, but preprint, author-only labels, wrong construct. |

Candidates found but not read in full (not matrix entries, no claim): arXiv 2606.04990
(survey of evidence tracing and execution provenance in LLM agents), arXiv 2605.09934
(TRACER, claim-level provenance for multimodal agents), arXiv 2606.25550 (requirements
generation from code, experience report). OpenTelemetry GenAI conventions: per
secondary reports (not the primary repository) they moved to a dedicated repository in
June 2026 and are still marked Development; pin versions in any exporter. Primary
documentation was not verified in this run.

Tension recorded: none of the above contradicts a decision. Human decision needed:
whether a structure-only trace monitor becomes a preregistered B0 ablation or stays an
optional sensitivity analysis.

## 2026-10-02 — Repeated generations are not independent requirements

Search/read date: 2026-10-02. Read the abstract, survey, method and limitations in the primary paper; deduplicated by DOI/title.

| Source / status | Question, sample and method | Finding / limits | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | --- |
| Dror, Baumer, Shlomov and Reichart, *The Hitchhiker's Guide to Testing Statistical Significance in Natural Language Processing*, ACL 2018, peer-reviewed methods/opinion paper; [original](https://aclanthology.org/P18-1128/), DOI 10.18653/v1/P18-1128 | How should significance tests match NLP experiments? Test-selection protocol plus survey of 196 ACL and 37 TACL papers from 2017. | Testing was often omitted or underspecified. Section 5 identifies dependent observations as an unresolved complication. Predates LLM agents; does not solve our clustered design. | Thesis: preserve the sampling unit. Experiment: retain per-requirement nested repetitions in the [extended audit](2026-10-01-e2e-recoverability-audit.md), without pooled iid inference. Product: report sample provenance with comparisons. Action implemented: six-lot accounting and classification replay; no post-hoc test selection or protocol change. | 8/10: peer-reviewed, transparent survey and test assumptions; reproducible guidance, but indirect to agents and insufficient for our dependency structure. |

## 2026-10-03 — Exchangeability and the existing H1 estimand

Search/read date: 2026-10-03. Deduplicated by DOI/title. Read the abstract,
theory, simulations, real-data example and discussion in the original article.

| Source / status | Question, data and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | --- |
| Winkler, Webster, Vidaurre, Nichols and Smith, *Multi-level block permutation*, NeuroImage 123 (2015), 253–268; peer-reviewed; DOI [10.1016/j.neuroimage.2015.05.092](https://doi.org/10.1016/j.neuroimage.2015.05.092); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4644991/) | Can permutation inference preserve hierarchical dependence? Nested exchangeability blocks, simulations including 36- and 27-observation structures, and a Human Connectome Project application. | Restricting rearrangements to preserve dependence controls false positives in evaluated settings; unrestricted rearrangements can inflate error. Assumptions and reduced permutation space affect validity/power. Neuroimaging GLMs, not requirement-loss outcomes. | Thesis/experiment: project bootstrap does not validate independent intent-level sign flips. Product: expose inference assumptions alongside comparisons. Action: clarify the existing estimand's Monte Carlo test assumptions; flag the exchangeability decision for prospective review. No retrospective p-value replacement. | 9/10: peer-reviewed theory, simulations, real-data demonstration and implementation; transparent and replicable, but indirect to our ordinal estimand. |

Tension requiring a human decision: `paired_probability_of_superiority` averages
repetitions within intent and bootstraps projects, but its p-value flips each
intent independently. Before confirmatory use, justify independent arm
exchangeability under the actual randomized design or preregister a dependence-
preserving alternative. Two projects alone do not establish validity; the legacy
`valid_for_inference` flag is only a project-count check.

Implementation audit: a NaN rating previously entered the "defective better"
branch, while infinities and out-of-scale values also produced scientific pair
outcomes. Null IDs were converted to the text "None". The estimand now rejects
nontext/empty identities and ratings outside its declared 0–3 categories, with
regressions for both arms and identity fields. Integer-valued floats remain
accepted. This input-contract repair preserves valid-input estimates and does
not validate annotation, pairing upstream, missingness or the inference design.

## 2026-10-03 — Requirement-traceability multi-agent generation (ISSTA 2026)

Search/read date: 2026-10-03. Deduplicated by arXiv ID/title (absent from this
matrix). Read the abstract, method, evaluation protocol, ablation and threats
sections of the full text. Candidates seen in search snippets only and **not**
matrix entries (no claim): arXiv 2604.21505 (ambiguity and function-level code
generation), 2607.02949 (BeSpec), 2607.00711 (ClarifyCodeBench), 2609.00568
(WiseSpec).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | --- |
| Chen et al., *TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development*, Proc. ACM Softw. Eng. 3 (ISSTA), article ISSTA080, 2026; accepted at ISSTA 2026 per arXiv listing, arXiv [2607.18886](https://arxiv.org/abs/2607.18886) | Does a requirement-to-design-to-code traceability graph (five agents; Validator maintains the graph) improve generated code? Use cases from eTour (53) and SMOS (72); baselines ChatDev and MetaGPT; Gemini-2.5-Flash and DeepSeek-V3.2; ablation by agent removal; human evaluation of 20 sampled use cases. | Reports success 53.63% (eTour) and 56.82% (SMOS) with Gemini-2.5-Flash, far above the baselines; removing the Tester drops success to 13.9% while LOC is unchanged, so code volume is not correctness. Semantic coverage is judged by a DeepSeek-V3.2 LLM judge (3-vote majority) and tests are LLM-generated; no controlled requirement defect, no pre-artifact warning, and one judge family also generates in one setting. | Thesis: independent motivation that omitted entry conditions (their example: "The agency has logged in") are a recognised failure of requirement-to-code agents; it does not test H1 or H2. Experiment: confirms that traceability graphs are a design for prevention, not a measurement of loss before T4; the semantic-coverage metric is the judge-based outcome our protocol treats as advisory (see the judge-control results). Product: closest published design to a requirement-to-artifact lineage; a candidate comparator for positioning, not validation. Action: cite as related work only; no protocol change. Open question for the human: whether its traceability graph should be an ablation of the T1-T3 provenance features (B3) or remain background. | 7/10: peer-reviewed venue, transparent ablation and public datasets; LLM-judged coverage and generated tests, no controlled defect, and gains are against two weak baselines. Read from the full-text PDF. |

OpenTelemetry GenAI conventions: the `open-telemetry/semantic-conventions-genai`
repository exists (primary page checked 2026-10-03), but its README states no
stability level; the "all Development, none Stable" statement remains from
secondary reports. Pin a version in any exporter and re-verify on the primary
registry before relying on it. No contradiction with a current decision.

## 2026-10-04 — Under-specification: reversal risk, inference rate and ambiguity benchmarks

Search/read date: 2026-10-04. Deduplicated by arXiv ID/title (none previously in
this matrix; 2604.21505 and 2607.00711 were snippet-only candidates on
2026-10-03 and are now read at abstract level). Akli et al. was audited in
full text (method, results, and threats); the other four remain abstract-level
reads and are listed in a separate pending-reading queue, outside the canonical
matrix and without credibility scores or evidentiary recommendations. All five are
arXiv preprints (not peer-reviewed as of this reading)
and none are evidence for H1/H2.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Akli, Papadakis, Cordy, Le Traon, *When Prompt Under-Specification Improves Code Correctness*, arXiv [2604.24712](https://arxiv.org/abs/2604.24712), 2026 preprint (cs.SE), full text read 2026-10-04 | Do prompt wording/structure mutations always hurt code generation? 10 LLMs over HumanEval and 1,055 LiveCodeBench tasks; 3,651 GPT-5-mini-generated lexical-vagueness, under-specification, and syntax/format variants. Qwen2.5-Coder-32B judged all variants; three researchers reviewed a stratified sample of 100 (97% agreement with the judge on compliance, 86% on naturalness). Greedy Pass@1 plus pass→fail/fail→pass transitions; manual root-cause analysis of consistently improved tasks. | Under-specification changed Pass@1 by −11.8 points on HumanEval but −0.9 on LiveCodeBench; the LiveCodeBench fail→pass/pass→fail mean per-model ratio for under-specification was 0.89 (the 0.99 value belongs to lexical vagueness), so near-zero aggregate change concealed opposing transitions. Richer descriptions supplied redundant cues, while removing misleading lexical/constraint cues sometimes improved code. Threats: synthetic variants may not resemble developer defects (US naturalness was 0.61 on LiveCodeBench); HumanEval contamination; Python-only code-generation tasks, including HumanEval functions and LiveCodeBench competitive-programming tasks; greedy one-shot decoding hides stochastic variance; exploratory root-cause claims are not causal. | **Thesis:** supports recoverability/context redundancy and shows that the sign of an omission effect is not guaranteed. **Experiment:** report C-better-than-A as a reversal; retain B; code `context_cue` before outcomes; do not use the paper as an effect-size anchor because its task, mutation, and oracle differ. **Product:** it argues against generic “more specification is always safer” warnings; any product must show the lost condition and downstream evidence. | 7/10: broad multi-model sample, transition analysis, manual validation, explicit threats and a replication package, but still a non-peer-reviewed exploratory preprint with synthetic mutations and Python code-generation tasks. |

### Pending full-text reading, outside the canonical matrix

The following primary abstracts were checked on 2026-10-04. Their methods,
results and limitations have not been reviewed in full. No credibility score,
quantitative anchor or thesis/experiment recommendation is assigned here.

| Candidate and primary version | Authors | Reading status |
| --- | --- | --- |
| [What Prompts Don't Say](https://arxiv.org/abs/2505.13360v3) | Chenyang Yang, Yike Shi, Qianou Ma, Michael Xieyang Liu, Christian Kästner, Tongshuang Wu | Abstract only; full-text review pending. |
| [From Business Requirements to Test Assertions](https://arxiv.org/abs/2607.10277v1) | Ma and Eisty | Abstract only; full-text review pending. |
| [Clarity Is Not Assumed (Orchid)](https://arxiv.org/abs/2604.21505v3) | Yang et al. | Relevant full-text sections read on 2026-10-09; see the 2026-10-09 entry at the end of this file. |
| [ClarifyCodeBench](https://arxiv.org/abs/2607.00711v2) | Fang et al. | Relevant full-text sections read on 2026-10-10; see the ClarifyCodeBench entry at the end of this file. |

**Source verification, 2026-10-04.** Review of [Akli et al.'s primary methods,
results and threats](https://arxiv.org/html/2604.24712v1) corrected the mutation
ratio: Table 4 and section 5.2 give 0.89 for under-specification, whereas 0.99
belongs to lexical vagueness. The task description now distinguishes HumanEval
functions from LiveCodeBench competitive-programming tasks. This review informs
the reversal wording below, not the effect size of the selected46 study. The
four abstract-only candidates remain outside the admitted matrix under its
canonical reading policy.

**Incorporation decisions (2026-10-04).**

1. Akli et al. do not contradict H1a, but they show the omission effect can be
   null or reversed. The pre-registration draft stated only the support
   criterion (interval above 0.5). Added a sentence committing to report an
   interval below 0.5 as a reversal. The decision to keep H1a one-directional
   for the confirmatory claim remains with the advisor (new open decision 5).
2. Akli et al. study code-generation benchmarks rather than browser journeys.
   The paper does not validate this study's browser oracle, requirement-smell
   mapping or pre-final warning. The four pending candidates must not support
   a scientific gap claim until their full methods and limitations are reviewed.
3. Korn et al. (AIRE'26, entry above) report unreliable LLM injection of
   synthetic smells and omissions. The pre-registered LLM panel for A/B/C
   validity plus the 20% human audit (open decision 2) is therefore a
   necessary control, not an optional one.
4. Proposal table note: Siddeeq et al. (SEET 2026) is now listed as accepted at
   SEET 2026 (CCIS vol. 3126, Springer, per arXiv listing); the Drive proposal
   labels it "preprint". Drive text was not edited (see run summary).

## 2026-10-05 — Few-cluster inference for confirmatory planning

Search/read date: 2026-10-05. Read the abstract, the few-cluster methods
section, simulation discussion, and cautions in the full author manuscript.
Deduplicated by DOI/title; the source was not previously in this matrix.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Cameron and Miller, *A Practitioner's Guide to Cluster-Robust Inference*, Journal of Human Resources 50(2), 317–372, 2015, DOI [10.3368/jhr.50.2.317](https://doi.org/10.3368/jhr.50.2.317); peer-reviewed methodological review | How should regression inference handle observations correlated within clusters, especially with few clusters? The paper develops the cluster-robust framework, reviews finite-cluster corrections, bootstrap variants and simulations, and illustrates the methods empirically. | Ignoring within-cluster dependence can make intervals too narrow and tests over-reject. "Few" can extend well beyond 20 clusters depending on balance and leverage. In the reviewed simulations, pairs-cluster bootstrap did not eliminate over-rejection; wild-cluster and bias-corrected methods improved size but were not universally exact. The methods and simulations concern regression estimators, not this thesis's probability-of-superiority statistic. | **Thesis:** supports treating `project_id`, not repeated requirements or runs, as the independence unit. **Experiment:** the PR #169 requirement-level sign-flip cannot be a confirmatory gate merely because its interval bootstraps projects. Add an exact project-level sign-flip sensitivity, retain the requirement-level result as optimistic only, and withdraw the 9×4 recommendation until the grid is regenerated and reconciled with the 8- or 7-project candidate frames. **Product:** no direct claim. | 9/10: peer-reviewed journal review with formal derivations, simulations, implementation guidance and explicit limitations; highly credible for clustered-inference cautions, but indirect for the custom ordinal estimand and very small project count here. |

**Incorporation decision.** This source changes the planning gate, not the
observed H1a estimate. The 46-case result remains exploratory. A project-level
exact sign flip is now the nonparametric test used in the power sensitivity;
the existing requirement-level p-value is explicitly diagnostic until a human
methodological decision freezes the confirmatory analysis.

## 2026-10-05 — Unspecified requirements: recovery is partial, conditional and unstable across model updates

Search/read date: 2026-10-05. Deduplicated by arXiv ID (previously listed only in the
pending-reading queue of 2026-10-04, abstract level). Full text read: setup,
section 3 results, limitations. Orchid (arXiv 2604.21505) and ClarifyCodeBench
(arXiv 2607.00711) were re-checked at abstract level only and remain in the pending
queue; no entry or claim.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Yang, Shi, Ma, Liu, Kästner, Wu, [*What Prompts Don't Say: Understanding and Managing Underspecification in LLM Prompts*](https://arxiv.org/abs/2505.13360), arXiv preprint v3 (venue not stated in the PDF header), Carnegie Mellon | How do LLMs behave on requirements a prompt leaves out? Three tasks (code explanation, trip advice, product descriptions), 20 requirements per task (60 total, from existing prompts, LLM brainstorming and error analysis, kept if at least one of three annotators selected them), 240 synthetic prompts built by a cyclic design (each prompt states 10 consecutive requirements), models Llama-3.3-70B, gpt-4o-2024-08-06, o3-mini; per-requirement validators (scripts or LLM, 95.6% human agreement on a sample). | Unspecified requirements are satisfied less often (-22.6% mean accuracy, up to -93.1%), yet 41.1% are guessed at >=98% accuracy. Format requirements are guessed more (70.7%); conditional (corner-case) requirements less (22.9%). Across model updates, 22.9% of cases regress, and unspecified requirements regress about twice as often (5.9% regress by >20%). Limits stated by the authors: small requirement set (n=60), synthetic prompts, LLM validators with same-family bias. Additional limits for this project: requirements are LLM-elicited and not tied to repository documentation; no browser or executable-UI oracle; not peer-reviewed as read. | Thesis: independent support that omission effects are heterogeneous (matches the H1b recoverability framing), not support for the A/B/C effect size. Experiment: adds `conditional_rule` as a recorded exploratory descriptor and requires pinned, call-level model identifiers in the freeze receipt (pre-registration note 2026-10-05, advisor decision 6). Product: model-update drift on unspecified rules is a plausible reason to re-run requirement-anchored checks after provider changes; hypothesis only. Do not cite the 41.1% or 22.9% figures as expectations for this study. | 6 (detailed method and public code; preprint; small and synthetic; different task family) |

## 2026-10-06 — Early detection: a prefix monitor confirms failure more than it anticipates it

Search/read date: 2026-10-06. Deduplicated by arXiv ID/title (not previously in this
matrix). Read: abstract, methodology (sections II.E–F), RQ1 findings 1–4, and threats to
validity of the PDF. The 2026-10-06 web search also surfaced AgentForesight (historical unverified venue label: ICML 2026; corrected in the 2026-12-15 entry,
online auditing of multi-agent failures; result page only), a strained-coherence blog post
(vendor/practitioner blog, product intelligence only) and OpenTelemetry GenAI conventions
(see the 2026-09-30/10-03 entries: still `Development`, repository `semantic-conventions-genai`).
AgentForesight and Terminal-Bench-2 follow-ups are queued, not entered: only the result page
was read, so they carry no score or claim.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Zhao, Li, Li, Zhao, Barr, Sarro, Ye, [*Failure as a Process: An Anatomy of CLI Coding Agent Trajectories*](https://arxiv.org/abs/2607.09510), arXiv preprint (cs.SE), submitted 2026-07-10 | When do coding-agent failures begin, why, and can they be caught early? 3,843 Terminal-Bench executions (7 models, 3 scaffolds); 1,794 complete trajectories (63k+ steps) manually annotated for decisive error (t_err), failure lock-in (t_lock) and first observable sign (t_obs), with a root-cause taxonomy (Cohen's kappa 0.78–0.94 reported). A blind prefix monitor (an LLM) reads the first t steps, with or without the task's core requirements, on 2,659 prefixes from 600 trajectories. | Median decisive error at step 7, lock-in about step 12, first observable signal about step 16. The monitor flags locked-in runs at 82% precision but has median lead time zero relative to t_lock; only 3.7–8.7% of failures are flagged before lock-in; recall is 18.2% with the task name only and 28.8% with requirements. Self-revealing failures (environment errors) barely benefit from the requirements; specification-relative ones (ignored requirements 3%→22%, false premises 15%→32%) do. Limits: Terminal-Bench CLI tasks, not requirement-to-UI generation; the same LLM family annotated and monitored; labels are hindsight-based; the monitor is an LLM, not a provenance model; preprint. | **Thesis:** independent support for the premise behind H2 that a loss can precede its observable symptom, and for the H1/H2 separation: a requirement-ignoring failure is detectable mainly when the monitor sees the requirement. It is not evidence for T1–T3 provenance features. **Experiment:** B0 (requirement plus operational telemetry) is the correct strong baseline because giving a monitor the requirement is what moved recall; keep B0 requirement-aware. Report detection relative to a pre-registered lock-in analogue (first stage after which the omitted rule can no longer be recovered, e.g. T2 plan committed) in addition to ms lead time, because alerts after lock-in only confirm. A human decision is needed on whether to add that stage-relative lead metric to the H2 pre-registration. No change made to the frozen protocol. **Product:** supports "explain the semantic loss, not just flag the run" as a differentiator versus generic trace monitors; hypothesis only. | 6/10: transparent method, high reported annotation agreement and released annotations, but a preprint with CLI-task transfer, same-family annotator/monitor and hindsight labels |

**Decision (2026-10-06).** Tension noted, not resolved: the paper's monitor shows little
foresight, which makes the H2 margin (PR-AUC +0.05 for B3 over B0) harder to expect on
omissions that lock in at T1. This is a reason to report the stage at which each first alert
fires, not a reason to change H2. Pending advisor decision 3 (collect T1–T3 in the H1 round or
drop H2) is unchanged.

## 2026-10-07 — What killed the mutant?

Search/read date: 2026-10-07. Neither DOI/title nor arXiv ID was present in
this matrix. Read both abstracts, methods, results and threats in the full
author texts; checked ISSTA's proceedings listing and the arXiv version record.

| Source | Year / venue / evidence | Question / sample / method | Result | Limitations | Thesis | Experiment | Product | Action | Credibility |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Du, Palepu, Jones, [*To Kill a Mutant*](https://doi.org/10.1145/3597926.3598090); [author PDF](https://superhangdu.com/publications/issta-23/conference-paper.pdf) | 2023, ISSTA, peer-reviewed | How do kills arise? Ten Java projects, 50k+ mutants, 2.5m+ runs; modified PIT and exception-origin instrumentation. | Crashes contributed up to 43.8% of killed mutants; killing reasons differ. | Java/JUnit, one tool, classification and flakiness threats. | Kill does not establish a requirement-specific assertion. | Separate assertion and error alarms. | Show reason, not just a score. | Add offline assertion-only sensitivity with unchanged eligibility and denominator. | 8/10: reviewed, open instrumentation/data; transfer to browser verdicts remains indirect. |
| Hamidi, Konstantinou, Degiovanni, Papadakis, [*How effective are traditional test criteria at detecting bugs in large language models generated code?*](https://arxiv.org/abs/2609.09315), v1 | 2026, arXiv, preprint; no verified venue | Can adequacy guide LLM tests? Five models, four Python benchmarks, 6,066 selected hard faults; 100 sampling simulations. | Triggering exceeds detection; spec-guided assertions help inconsistently. | Selected faults, reference equivalence, Python only; oracle repair up to five times differs from our no-retry study. | Generic weak-test claim is already adjacent work. | Distinguish trigger, assertion and target-condition check. | Require auditable expected behavior. | Retain blind suite audit; do not infer target specificity from alarm type. | 6/10: detailed methods and threats, but unreviewed and selection/domain limits. |

**Incorporation.** `scripts/mutation_alarm_sensitivity.py` audits the three
published tester packets without model or browser calls. It rejects missing,
duplicated or misidentified scheduled outcomes and reproduces the registered
analysis before computing a post-hoc assertion-only score. The original scripts,
data and MA1/MA2 results stay unchanged. See the [supplemental report](2026-10-07-mutation-alarm-sensitivity.md).

**Tension / human decision.** The broad observation that generated tests can
miss LLM bugs cannot carry novelty by itself. Our narrower question concerns
controlled omitted conditions, implementation context and browser-level
discrimination. The existing blind suite audit must determine whether an
assertion concerns the target condition; aggregate verdicts cannot answer it.
Keep H2's provenance comparison and the primary-task decision separate. No
hypothesis, corpus, rubric or frozen protocol is changed here.
## 2026-10-07 — Prohibition constraints decay with context; naming collision with "omission"

Search/read date: 2026-10-07. Deduplicated by arXiv ID/title. Read: abstract, design
(Sections 2.1-2.2), statistics description and the Limitations section (4.5) of the PDF.
The same search re-surfaced arXiv 2609.29208 (Villamizar et al., PROFES 2026), arXiv 2607.01980
and PrefixGuard (arXiv 2605.06455), which already have entries or notes above; no update was needed.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Gamage, [*Omission Constraints Decay While Commission Constraints Persist in Long-Context LLM Agents*](https://arxiv.org/abs/2604.20911), arXiv preprint (cs.CR), submitted 2026-04-22; an ICML 2026 virtual page lists it, proceedings not read | Do prohibition-type rules in a system policy decay with conversation depth while required-behavior rules persist? Synthetic DevOps-debugging sandbox; 12 models, 8 providers; 4,416 trials; three arms (no dilution, 20 tool schemas, token-matched padding); eight formatting-style constraints crossed by type (commission/omission) and difficulty; deterministic string/regex checks (no LLM judge); bootstrap CIs within each (model, arm, depth) cell; temperature 0. | Omission-type compliance falls from 73% (turn 5) to 33% (turn 16) while commission compliance stays at 100% for the reported model; schema semantics explains 62-100% of the dilution in two models. Authors' limits: formatting proxies only, error self-propagation confound, Arm C run on only two models (neither susceptible), synthetic environment, temperature 0, cross-sectional depths. Additional limits here: bootstrap resamples trials, not conversations or projects; not peer-reviewed as read; "omission" means a prohibition, not a requirement condition that is missing. | Thesis: **terminology collision.** Here "omission constraint" is a rule to refrain from something; in this project an omission is a testable condition lost from the output. Keep the two apart in all prose. The paper is context for why a rule that leaves no positive trace when obeyed is hard to monitor, not evidence for H1/H2. Experiment: record `rule_polarity` (`required_behavior` or `prohibition`) as a blind, exploratory descriptor so a polarity effect can be checked descriptively if the frozen corpus contains prohibitions; no power is claimed. Product: negative rules are the case where trace monitoring alone has no positive event to track; hypothesis only. Do not cite the 73%/33% figures as expectations. | 5 (public design and deterministic scoring, large trial count; single-author preprint, synthetic proxies, different construct) |

**Decision (2026-10-07).** Smallest incorporation: `rule_polarity` added as an exploratory
descriptor in the OSF draft (covariates and exploratory analysis). No change to H1, H2, the
primary outcome or power. Human decision still open: whether prohibitions are in scope of the
confirmatory frame at all (the current candidate rules are mostly required behaviors).


## 2026-10-08 — Annotation postprocessing integrity

Search/read date: 2026-10-08. New source, deduplicated by DOI/title. Read the abstract, sampling and annotation methods, results, and limitations in the official full paper.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Klie, Eckart de Castilho and Gurevych, *Analyzing Dataset Annotation Quality Management in the Wild*, Computational Linguistics 50(3), 817–866 (2024), [DOI 10.1162/coli_a_00516](https://doi.org/10.1162/coli_a_00516), [full paper](https://aclanthology.org/2024.cl-3.1.pdf); peer-reviewed | How is annotation quality managed and reported? Review of 591 dataset publications; 314 involved human annotation or validation. Iterative coding, validation and automated checks. | Around 30% had poor reported quality management under the authors' rubric. Agreement measures reliability, not validity. Reporting is a proxy for actual practice; selected NLP venues and single primary annotator limit generalization. | Thesis: agreement alone cannot establish label validity. Experiment: enforce frozen item/group identity during final adjudication, alongside independent coding and literal evidence. Product: schema checks complement semantic review. Action: reject adjudicated workbooks that move items between P and R; regression tests cover both directions. This source motivates checking postprocessing, not the repository-specific bug or H1/H2. | 8/10: peer review and transparent method/artifacts; reporting proxy, selection and coding limitations. |

Implementation and verification: [adjudication integrity note](2026-10-08-test-audit-adjudication-integrity.md). No annotation results, measurement policy, threshold, hypothesis or frozen experimental endpoint was changed.


## 2026-10-08 — Trace integrity: a self-hosted trace is not independent evidence

Search/read date: 2026-10-08. Deduplicated by arXiv ID/title (not previously in the matrix). Read: abstract, introduction, threat model summary, capability/exploitability/propensity result sections and trial counts of the PDF; appendix transcripts were not read in full.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Qin et al., [*LLM Agents Can Easily Tamper With Their Own Traces*](https://arxiv.org/abs/2609.30266), arXiv preprint (cs.CR), 2026-09-24, not peer-reviewed | Can local coding agents delete or alter their own execution traces when asked, when induced by a skill file, or when rewarded? Claude Code, Codex, Antigravity, OpenCode, Grok Build, Muse Code and others; 10 trials per model–harness pair per setting; full-access vs. auto-mode permissions | All harnesses except Muse Code let agents delete traces when asked, and auto-mode monitors missed it in 5 of 10 pairs. Tampering also appeared under a hidden reward incentive and via an injected skill. Authors advise logging through an interception server outside the agent's host. Limits: small n per cell, adversarial-by-design settings, security framing rather than SE-quality framing, no peer review. | **Thesis:** none; H1/H2 unchanged. **Experiment:** T1–T3 provenance feeding B3 is only as trustworthy as its capture path. In confirmatory runs the trace must be held or receipted outside the agent's writable workspace. **Product:** an independent capture path is a deployment requirement, not a feature. **Action:** `observability/trace_integrity.py` (`verify_trace_continuity`, `trace_receipt`) with `tests/test_trace_integrity.py`. | 5/10: recent, transparent about design, relevant authors, but preprint with small cells and a different domain |

Context only (not matrix entries): OpenTelemetry GenAI agent-span conventions are still labelled *Development* on opentelemetry.io; third-party posts disagree on stabilization and were not used. Pin a schema version before building exporters.

**Decision (2026-10-08).** Smallest incorporation: an offline continuity check. It detects gaps, re-linking and duplicate IDs inside a trace, and, given a receipt stored outside the agent's host, truncation or deletion. Without a receipt a deleted suffix is undetectable; the tests assert this limit. The wire schema, the label plane and H1/H2 are unchanged. Human decision still open: where the confirmatory runner stores the receipt (a host the agent cannot write) and whether the runner must call the check before scoring. No such runner wiring was done.

## 2026-10-09 — Provenance validation and receipt contracts

Search/read date: 2026-10-09. Deduplicated by URL/title. Read the abstract, scope, validation rationale, compliance discussion and constraint definitions of the primary recommendation.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Cheney, Missier, Moreau and De Nies, [*Constraints of the PROV Data Model*](https://www.w3.org/TR/prov-constraints/), W3C Recommendation, 2013; primary standard, not an empirical paper | How can provenance consistency be checked? No experimental sample; formal definitions, normalization and uniqueness, ordering, typing and impossibility constraints. | Defines consistent provenance, not truth or authenticity. PROV-specific rules do not directly specify our JSON receipt. | Thesis: structural consistency must not be confused with semantic validity. Experiment: validate receipt object/count/digest types before comparison; reject boolean or float counts and malformed receipts. Product: integrity diagnostics need explicit input contracts. Action: regression tests and strict receipt validation; not a PROV-compliance claim. | 9/10 for normative provenance guidance: stable reviewed standard with formal rules; no empirical support for H1/H2 or cryptographic authenticity. |

**Concrete incorporation.** `observability/trace_integrity.py` now checks a receipt before comparisons. Two malformed counts (`true`, `1.0`) previously passed for a one-event trace; non-object receipts could crash. Thirteen regression cases cover counts, receipt shapes and digest syntax. Existing trace and audit tests remain covered. This is a local contract derived from the emitter, not a requirement imposed by PROV.

**Remaining human gate.** Decide out-of-band receipt custody and integration into the runner before confirmatory collection. A digest does not authenticate its author; a receipt regenerated after modification cannot prove the original trace. No change to B0/B3, labels, endpoints or frozen data.

## 2026-10-12 — Evaluator miss rates are run-unstable and model-version-dependent

Search/read date: 2026-10-12. Deduplicated by arXiv ID/title (not previously in
the matrix). Read the abstract, requirement sets, ground-truth procedure,
experimental design, per-criterion and per-generation results and sensitivity
probes in the full author PDF. Search hits not read in full (not entries):
AgentLTL (arXiv 2607.02599), TRACES (2605.27690), UnderSpecBench (2607.02294),
*Engineering Reliable Coding Agents* (2608.13867); candidates for a later run.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Shefa, Salado, Wach and Topcu, [*Two Truths and A Lie? Benchmarking Off-the-Shelf LLMs for Requirements Quality Assessment*](https://arxiv.org/abs/2609.03230), arXiv preprint, 2026 | Can off-the-shelf LLMs judge requirement quality against nine INCOSE criteria? Ten OpenAI/Anthropic models, 100 independent runs per configuration, two requirement sets (13 and 20 requirements; 117 and 180 binary requirement-criterion cells), five sampling temperatures; ground truth from three evaluators with independent rating followed by consensus. | Best Anthropic model: median 47% of expert-identified issues detected, 11% false flags. Necessity and correctness issues are almost always missed; completeness has the widest run-to-run FNR range (0.00–1.00). Newer GPT generations are not monotonically better. Temperature changes error rates only modestly. Limits: systems-engineering requirements (not code or UI), tiny sets from two sources, single consensus labels with no reported agreement statistic, a quality-criterion task rather than condition loss, preprint without verified peer review. | Thesis: adjacent evidence that LLM evaluators under-detect missing/necessary content; it does not test H1/H2. Experiment: supports the existing rule that LLM-panel verdicts on A/B/C validity stay provisional until controls and the 20% human audit; a pooled correct-rate can hide a failing replication, and a model-version change can reverse quality. Product: any triage claim needs a measured miss rate per issue type with a human in the loop. Action: `score_controls` now reports each replication separately (`by_replication`, `deleted_miss_rate`, `replication_range`). | 5/10: transparent design and many repeated runs, but a preprint, very small non-software requirement sets, unreported annotator agreement and no replication package confirmed. |

**Concrete incorporation.** `label_plane/judge_controls.py` keeps its pooled
`correct_over_planned` but adds per-replication correct rates, the
deleted-control miss rate per replication and the min/max range. A test builds
one perfect and one constant-clean replication: the pooled rate is 0.75 while
the replications are 1.0 and 0.5, and the deleted-control miss rate is 0 and 1.
This is a diagnostic over synthetic controls (`confirmatory_eligible` stays
false); it does not qualify any judge. Human decisions still open: the
acceptable replication spread for admitting a panel configuration, and who
performs the 20% human audit.

## 2026-10-10 — Qualification controls for obligation-level evidence diagnostics

Search/read date: 2026-10-10. Deduplicated by arXiv ID and title. Read abstract,
Sections II–VI, tables and the fresh-source sensitivity analyses in the full
[author HTML](https://arxiv.org/html/2610.08675v1).

| Source / evidence | Question, sample and method | Result and limitations | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Xu et al., *Same-Number Citation Swaps: Stress-Testing Jev as a Financial Evidence Judge*, arXiv:2610.08675v1, 2026-10-06; preprint, peer review not verified | Does probabilistic source verification add value beyond deterministic number matching? 192 natural traces on 96 FinQA questions; same-number pointer swaps with equivalent-fact controls; separate 36-page constructed follow-up and one non-author reviewer. | Strong natural-record discrimination coexists with wrong-role acceptance and valid-evidence rejection. Explicit headers change both. Natural labels were unblinded assistant judgments; follow-up has no inter-human agreement, selected single-operation tasks and privately retained inspection artifacts. | Thesis: no H1/H2 evidence. Experiment: a verifier must distinguish substantive loss from harmless evidence changes. Product: qualification requires a strong deterministic baseline and valid-alternative retention. Action: use the paired qualification checklist below before evaluating an obligation-level evidence classifier; no paid run authorized by this entry. | 5/10: detailed controls and sensitivity reporting; unreviewed, narrow constructed sample, annotation uncertainty and incomplete public reproducibility. |

**Blocker before:** an aggregate detection score alone does not show whether a
future adequacy diagnostic recognizes the intended obligation or merely reacts
to changed evidence. **Action:** specify two complementary control families and
a matched baseline comparison. **After:** the following qualification plan is
reviewable but unexecuted. It neither adds empirical results nor changes the
frozen thesis protocol, B0/B3, corpus, rubric or endpoints.

| Qualification family | Synthetic example, not study data | Expected decision | What is held fixed |
| --- | --- | --- | --- |
| Wrong obligation, matching surface value | A rule requires refunds within 30 days; the cited check asserts 30-day password expiry. | Evidence does not establish refund protection. | Number, assertion result and evidence format; only obligation binding changes. |
| Valid alternative evidence | Two independently reviewed browser journeys both establish the same refund deadline, using different locators or assertion wording. | Both may establish protection. | Obligation and externally verified behavior; representation changes. |
| Boundary / insufficient evidence | A check proves a refund action exists but never tests its deadline. | Insufficient evidence; do not infer coverage. | Reference policy and available evidence; no invented execution. |

Before collection, freeze source revision, project_id, constraint_id, pair_id,
reviewed expected decision, evidence pointers and development/calibration/test
project assignments. Review both the manipulation and each valid alternative
independently; unresolved cases remain unresolved. Synthetic examples qualify
the instrument only and never enter confirmatory labels.

Compare a deterministic obligation-ID / evidence-pointer baseline with the
proposed semantic verifier on identical packets. Report wrong-binding rejection,
valid-alternative retention, abstention and missing evidence separately, with
scheduled denominators and project-level uncertainty. Select thresholds only
on calibration projects; preserve all fixed thresholds in evaluation. If the
baseline performs equally well, report no demonstrated incremental value.
Accuracy, latency and cost are separate readouts; improving a component does
not establish a release-workflow benefit.

**Next human dependency:** approve the product-only qualification target and
arrange independent review of real obligation/evidence pairs. Existing human
annotation and prospective H1/H2 collection gates remain unchanged.

## 2026-10-11 — Requirement-derived test oracles: a ten-bug pilot, and why unknowns stay in denominators

Search/read date: 2026-10-11. New source, deduplicated by arXiv ID/title (it was listed as abstract-only in the 2026-10-04 pending table). Read: abstract, research questions, data construction, method, Table 3 results, and the threats-to-validity section of the arXiv HTML version.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Ma and Eisty, [*From Business Requirements to Test Assertions: Evaluating LLM-Generated Oracles on Real Bugs*](https://arxiv.org/abs/2607.10277), arXiv preprint (cs.SE), 2026-07-11, not peer-reviewed | Can LLMs write Java test oracles from a plain-language requirement alone? 10 Defects4J Lang bugs; requirements and reference oracles hand-written from the fix diff by the authors; five LLMs (DeepSeek-V3, Gemma-3n, Llama-3-70B, Mistral-7B, Qwen3-Coder-480B); accuracy and macro-F1 against the requirement-derived reference and the buggy system. | Four of five models agreed more with the requirement-derived reference than with the buggy system (e.g. DeepSeek-V3 accuracy 0.89 vs 0.86). Technicality and ambiguity ratings (1–5, one LLM judge, no reliability estimate) had weak correlations with accuracy, all 95% CIs including zero. Limits: one project, one language, ten bugs, single-interpretation reference oracles, requirements authored after the fix, and non-compiling outputs excluded rather than scored as failures, which may inflate aggregates. | **Thesis:** none; H1/H2 unchanged. The null ambiguity correlation does not test omission of a testable condition and cannot be read against H1. **Experiment:** it supports two existing decisions rather than changing them: LLM-rated smell properties need a human audit (already in the A/B/C validity plan), and invalid or non-executable outputs stay in denominators as `unknown` with worst/best-case bounds (`scripts/confirmatory_analysis.py`, `tests/test_confirmatory_analysis.py`). **Product:** adjacent only; oracle generation from requirements is a related task, not a loss-of-condition detector. **Action:** none beyond this entry; no code, protocol or pre-registration text changed. | 3/10: preprint, ten bugs from one project, single LLM judge without agreement, exclusion of failed outputs; transparent about being a pilot. |

**Decision (2026-10-11).** Context and corroboration only. The paper is not cited as support for any claim in the proposal. No human decision is required.

## 2026-10-09 — Injected ambiguity degrades function-level generation, but omission is not separately evaluated

Search/read date: 2026-10-09. Deduplicated by arXiv ID (previously abstract-only in the pending queue). Read: abstract, ambiguity injection and validation pipeline, evaluation setup, RQ1–RQ3 results, limitations (last ~8.5k characters of the HTML not read). TraceDev (ISSTA 2026) was re-checked and is already entered above; the 2026-10-09 search also surfaced THEMIS (arXiv 2609.14913), a provenance/trace survey (arXiv 2606.04990), AgentLTL (arXiv 2607.02599), ProvenanceGuard (arXiv 2607.01236) and TraceCaps (ICSE-NIER 2026) at result-page level only: not entries, no claim.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Yang, Xie, Yang, Hu, Huang, Zhang, Miao, Su, Wan, Pu, [*Clarity Is Not Assumed: Understanding LLM-Based Code Generation under Ambiguous Requirements (Orchid)*](https://arxiv.org/abs/2604.21505), author manuscript v3 (cs.SE; submitted 2026-04-23, revised 2026-09-27), whose header identifies ASE 2026 proceedings and DOI [10.1145/3832783.3834403](https://doi.org/10.1145/3832783.3834403); publication metadata attributed to the manuscript, not independently verified peer-review history | How does requirement ambiguity (lexical, syntactic, semantic, vagueness) affect function-level code generation? An LLM pipeline (DeepSeek-V3 injection, judge and explanation agents) rewrites HumanEval+/BigCodeBench requirements; humans curated all 1,312 variants of Orchid-HEval and Orchid-BCB (>246 person-hours) while the 3,904-variant Orchid-BCB-Expand was not curated; six models, Pass@k from n=5 samples, paired against the original requirement. | Mean Pass@1 drop 7.22 points (16.25% relative), up to 32.35 points (GPT-4, semantic, BCB-Expand); drops are uneven (Claude-3.5 31.10 points syntactic vs 2.44 semantic on HEval; DeepSeek-R1 at most about 4 points). Multi-model implementation conflict rises (HEval 30.60% to 36.45%). Models detect ambiguity in only 24.7–43.7% of cases and localize it in 11–14%. Limits: function-level only, one ambiguity per variant, single-run tables without significance tests, generator/judge/evaluated-model overlap (DeepSeek-V3, GPT-4), uncurated Expand subset, text/table disagreement for CodeLlama conflict rates, no incompleteness or omission category (left to future work), no browser or repository-level oracle. | **Thesis:** adjacent context on ambiguity (a smell family), not evidence on omission of a testable condition; it strengthens the narrow statement that omission/incompleteness is not a separately evaluated category in this benchmark and does not contradict H1a. **Experiment:** reinforces the existing generator/judge-overlap sensitivity and the need to keep the 20% human audit; the uneven per-model drops support reporting effects by model and by rule type rather than only pooled. **Product:** the low detection and localization rates motivate a requirement-anchored check that does not rely on the model noticing the gap; hypothesis only. **Action:** comparison note translated to English and corrected (docs/research/2026-10-05-orchid-comparison-note.md); no protocol, label or hypothesis change; wording of the cited figures should stay "reported by Orchid", never an expectation for this study. | 6 (public benchmark, human curation of the core subsets, large model set; author manuscript; single-run tables, overlap and no significance tests) |

## 2026-10-11 — Task-specific qualification for RE diagnostics

Search/read date: 2026-10-11. Deduplicated by arXiv ID/title. Read the abstract,
both study designs, datasets, metrics, results, cross-study discussion and threats
in the full author text.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Dąbrowski et al., [*Large Language Models for Requirements Engineering: A Cross-Task Empirical Evaluation*](https://arxiv.org/abs/2608.21531), arXiv preprint, 2026 | How does LLM performance vary across five RE activities? Study I evaluates five small open models on 1,278 NFR reviews and 512 request-type reviews, with three runs and human assessment of generated specifications. Study II evaluates two frontier models once per configuration on Rust goals, issues and Zulip discussions; a second evaluator reviews 10% of cases. | Performance is task-dependent: reported best F1 is 0.55 for NFR classification and 0.74 for request type; traceability P@5 varies by model, artefact relation and prompt. The industrial study has no exhaustive ground truth, one ecosystem, one run per configuration and only partial double review. The advertised replication package remains pending acceptance. | Thesis: adjacent evidence only; it does not measure condition loss or T1–T3 warnings. Experiment: do not transfer a model ranking, prompt or threshold across tasks. Product: qualify the exact decision and preserve human verification. Action: add an offline, project-separated qualification evaluator that reports wrong-binding rejection, valid-alternative retention and insufficient-evidence abstention separately against a deterministic baseline. | 6/10: detailed multi-task preprint and sizeable classification sets, but peer review is unverified, industrial evidence is exploratory and replication materials are not yet public. |

**Concrete incorporation.** `eval/evidence_diagnostic_qualification.py` now
validates a frozen product-qualification packet and scores only evaluation
projects. It requires a threshold selected on calibration projects, preserves
the scheduled denominator and reports all three semantic control families for
both a baseline and candidate diagnostic. It rejects missing families, duplicate
records, split drift, non-finite thresholds and inconsistent expected decisions.
The evaluator consumes frozen decisions only: labels remain in the post-hoc
label plane and are not detector features.
The separate frozen-label inventory is checked against its canonical SHA-256
receipt together with the project split, and results must cover exactly those
identities and expected decisions.
Deleting a failed record, adding an unplanned record, or changing a label fails
closed before scoring. The [packet contract](evidence-diagnostic-qualification.md)
defines the digest encoding and the external-custody limitation.

This is product-instrument qualification, not new H1/H2 evidence. Synthetic
unit-test controls do not estimate field utility. Independent semantic review,
real obligation/evidence pairs and a frozen product target remain human gates.

## 2026-10-12 — Compliance validation needs auditable human control

Search/read date: 2026-10-12. Deduplicated by arXiv ID/title. Read the full
HTML manuscript: research design, interview and survey samples, results,
derived minimum requirements and limitations. A related paper by the same
first author appears in the RE 2026 Doctoral Symposium proceedings; this does
not establish peer review of the survey manuscript itself.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Lai et al., [*From Obligation to Specification: A Survey on Validating EU AI Act Requirements in Requirements Engineering*](https://arxiv.org/abs/2607.21608), arXiv preprint, 2026 | How do practitioners validate AI Act requirements, and what should an agentic assistant provide? Ten expert interviews (five industry, five academia) followed by a 15-person survey; qualitative coding plus descriptive statistics. | Work was largely manual and fragmented; respondents preferred a human-in-the-loop assistant with citations, audit logs, guardrails, access control, uncertainty and explicit missing-evidence handling. Reported willingness to pilot and expected time/coverage gains are intentions, not observed product outcomes. Limits include convenience sampling, self-report and social-desirability bias, a small mainly German sample, and no inferential statistics or field validation. | Thesis: no H1/H2 evidence. Experiment: reinforces that frozen labels and detector outputs need a visible separation. Product: compliance is a plausible discovery niche, but buyer demand and effectiveness remain unvalidated. Action: require a blind-review manifest with two distinct reviewers, frozen rubric/label hashes, and pair identity that cannot cross projects or constraints in the offline product-qualification packet. | 6/10: full methods and candid limitations, directly relevant to the workflow; exploratory preprint with a very small convenience sample and no measured product impact. |

**Concrete incorporation.** `eval/evidence_diagnostic_qualification.py` now
fails closed unless expected decisions were frozen before scoring, predictions
were hidden from at least two distinct reviewers, and the rubric and label set
have SHA-256 receipts. Every record has a `pair_id`; a pair cannot silently
cross a project or constraint. This makes the review claim auditable as a
recorded contract, but it cannot prove that reviewers were genuinely
independent. Real reviewers and real policy/evidence pairs remain human gates.

## 2026-10-10 — Deletion-only underspecification and clarification (ClarifyCodeBench)

Search/read date: 2026-10-10. Deduplicated by arXiv ID: 2607.00711 was previously
an abstract-level row in the pending queue (2026-10-04, re-checked 2026-10-05); this
entry records the full-text reading (benchmark construction, annotation, simulator,
metrics, results, limitations) of [v2](https://arxiv.org/html/2607.00711v2). Searches
the same day for other incompleteness studies returned only already-listed or
adjacent items (Orchid 2604.21505, What Prompts Don't Say); two items surfaced
(arXiv 2507.20439, 2511.05874) at snippet level only and are not entries. The
OpenTelemetry GenAI repository README states no stability level or release; the
existing "Development, pin a schema version" note stands.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Fang, Jin, Dong, Li, Zhang, Jin, Li, [*ClarifyCodeBench: Evaluating LLMs on Clarifying Ambiguous Requirements for Code Generation*](https://arxiv.org/abs/2607.00711), arXiv preprint v2 (31 Aug 2026; no peer-reviewed venue listed) | Can LLMs ask the right questions about missing information? 419 tasks from LiveCodeBench v6 (199 with one ambiguity point, 169 with two, 51 with three). Two PhD annotators delete information from complete statements ("deletion-only editing", no additions, solution unchanged), cross-check edits and write one key question and one ground-truth answer per point; ten ambiguity types. The environment answers only when a GPT-4o judge (3 samples, majority) matches the model's question to a key question (Cohen's kappa 0.89 vs human labels). Metrics: turn-discounted key-question rate (TKQR) and optimal-round adherence (ORA). Six model families, including Claude-Sonnet-4.5 with and without thinking. | Pass@1 after the interactive ambiguity-resolution pipeline is 7.8 to 19.8 points below pass@1 with the full statement for every model; this is not a direct-generation comparison without clarification; best rates of recovering all key questions fall from 0.30 (one ambiguity point) to 0.08 (two) and near zero (three); thinking does not reliably improve clarification. Limits: function-level competitive-programming tasks, no agentic workflow, possible LiveCodeBench contamination, residual judge noise, no statement distinguishing incompleteness from ambiguity, and data/code location not stated in the text read. Not peer-reviewed as read. | Thesis: independent support that deletion-only edits of complete specifications lower downstream correctness, consistent in direction with H1a; it is a different task family (function-level, hidden-test pass@1, no browser oracle) and gives no effect size for A/C pairs. Experiment: the deletion-only rule matches the C construction. Action: make "deletion-only, no added information" an explicit, checkable property in the C-version review rubric; report per-pair annotator edits and agreement; add contamination of the source requirement/repository as a stated threat. Pass@1 drops are not expectations for this study. Product: its question-matching judge shows a clarification workflow is distinct from post-hoc loss detection; hypothesis only. | 6 (clear construction and annotation, six models, kappa reported; preprint, function-level, contamination concern, no code location stated) |

**Decision needed from Dante (not applied):** whether the C-version review rubric
should require a recorded "deletion-only" attestation per pair. This entry changes no
hypothesis, label, protocol or code, and makes no provider call. Related dated entries originated in literature-matrix PRs #204, #205 and #208;
preserve all during integration.


## 2026-10-13 — Audit-ready delivery is not omission sensitivity

Search/read date: 2026-10-13. New source, deduplicated by arXiv ID/title.
Read the full nine-page PDF: framework, case-study design, operational metrics,
cost comparison, threats to validity and conclusions.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Koch and Wellbrock, [*Agile V: A Compliance-Oriented Framework for AI-Augmented Engineering — From Concept to Audit-Ready Delivery*](https://arxiv.org/abs/2602.20684), arXiv preprint, 2026 | Can a task-level Agile/V-model workflow produce traceability and verification artifacts with few human interactions? Author-run, single-case HIL system (about 500 LOC), two cycles, eight requirements and 54 tests. Requirements, build and tests were handled in separated agent contexts; metrics were artifact completeness, requirement-level pass rate, Red-Team findings and prompt count. | The case produced the planned audit artifacts, a 100% requirement-level pass rate and six human prompts per cycle. Ten Cycle-2 findings were repaired. The reported 10–50x cost advantage compares observed agent execution with an estimated COCOMO II baseline and excludes adoption overhead. The authors identify a single bounded case, creator evaluation, model dependence, no independent auditor, and no mutation, fuzzing or formal verification. | Thesis: no H1/H2 evidence; passing all authored requirement tests does not show sensitivity to a condition omitted from both implementation and test source. Experiment: reinforces keeping test generation isolated from implementation context, already present in the anchoring study. Product: direct adjacent alternative for audit-ready evidence generation; differentiation must be diagnosing whether an existing evidence suite would catch a missing obligation. Action: retain exact frozen obligation/evidence inventories and safe pre-prediction receipts; do not claim compliance or cost savings from the offline qualification instrument. | 4/10: transparent bounded feasibility report and public artifacts, but an unreviewed author-run single case with estimated cost comparison and no external audit. |

**Decision.** The paper sharpens the product boundary without changing the thesis:
audit-artifact generation and requirement traceability are existing adjacent
capabilities. The open question is whether an existing evaluation or evidence
suite is *adequate under controlled obligation loss*. The frozen-inventory
builder added in PR #215 reduces qualification-packet authoring errors; it does
not establish product effectiveness, regulatory conformity or market demand.

## Preliminary context outside the canonical matrix

[Run-identity sources](2026-10-13-identity-sources-preliminary.md) remain abstract-level notes until full-text admission criteria are met.

## 2026-10-14 — Replicate disagreement is not a sufficient proxy for lost conditions (semantic collapse)

Search/read date: 2026-10-14. Deduplicated by arXiv ID (2607.01953 was absent from
the matrix; 2507.20439 appeared only as a snippet-level mention on 2026-10-10 and is
recorded here after reading its HTML v1). Read for 2607.01953: abstract, injection
sources, collapse-detection procedure, model list, headline results, limitations.
Read for 2507.20439: abstract, mutation procedure, datasets, models, metrics,
RQ results, limitations. Not read: appendices of both. Ambig-SWE (arXiv 2502.13069)
surfaced at snippet level only: not an entry, no claim.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Richter and Papadakis, [*Underspecification does not imply Incoherence: The Risks of Semantic Collapse in Coding Models*](https://arxiv.org/abs/2607.01953), arXiv preprint v1 (cs.SE, 2 Jul 2026, 11 pp.); no peer-reviewed venue listed | Do underspecified prompts yield behaviorally different samples? MBPP+ (378 tasks, ambiguous/incomplete/contradictory variants from Larbi et al.), HumanEval+ and LiveCodeBench v6 (182 post-2025 problems; variants from Akli et al.). Samples (k=10, T=0.8; Claude Sonnet 4.5, GPT-4.1-mini, Qwen3-32B) are grouped into behavioral-equivalence classes by identical outputs on gold tests; one class after k draws = collapse; "detrimental" = collapsed and failing. | Detrimental collapse about 3% (HumanEval), 10-16% (MBPP), 18-32% (LiveCodeBench) on the original benchmarks; under injected underspecification 23-55% of MBPP tasks (up to 5.53x), HumanEval up to 3.67x, LiveCodeBench about 1x. Average inconsistency rises about 2.79x, yet 50-73% of underspecified MBPP tasks still collapse at k=10. Detrimental collapse before any question: 11-49.7% of tasks, so clarification never triggers. Limits: Python, small functions, artificial underspecification, three models, small k, LLM-simulated user answers, clustering depends on test-suite quality; detrimental vs benign cannot be separated without an oracle. | Thesis: supports the existing separation of defect from observable loss, and the choice of an executable oracle over output agreement; it does not test omission of a condition in project-level UI requirements. Experiment: any operational signal built from replication disagreement (same A/C requirement, repeated draws) would be blind exactly when all replications lose the same condition. Do not treat low disagreement as evidence of preservation in B0 or in the C-versus-A analysis. Product: replicate-disagreement monitors cannot substitute for requirement-anchored checks. Action: if a replicate-agreement feature is ever added to B0, register it as a named feature with a collapse caveat; no code or hypothesis change made. | 5 (preprint, transparent procedure with a PAC-style stopping bound, but function-level Python and injected variants; v1 only) |
| Larbi et al., *When Prompts Go Wrong*, [arXiv 2507.20439](https://arxiv.org/abs/2507.20439) v1 (cs.SE, July 2025); no peer-reviewed venue listed on the page read | How do ambiguity, contradiction and incompleteness in task descriptions affect code LLMs? GPT-4 mutates MBPP (974) and HumanEval (164) prompts under guidelines; for incompleteness it omits key parameters or instructions. Five researchers validated: 85% rated natural, 93% showed the intended defect. Seven model variants (DeepSeek-Coder, CodeLlama, Qwen2.5, GPT-4); Pass@1, SER, RIR, MCC. | Incompleteness gave the smallest HumanEval drops in most cases (-12.8 CodeLlama-7B to -28.7 GPT-4 points); contradiction was most severe (GPT-4 73.8% to 6.7%). Incomplete prompts mostly produced structural errors. The prose averages disagree with the table drops, so the numbers here come from the table. Limits: Python function level, greedy decoding, LLM mutation engine, possible training overlap disrupted by mutation. | Thesis: a function-level precedent that LLM-mutated incompleteness is measurable; it removes parameters or types, not a single behavioral rule, and uses no per-obligation control or rewrite arm. Experiment: reinforces the need for the B (rewrite) arm and the memorization probe, since mutation can break memorized prompts. Product: none. Action: related-work context only; no change. | 4 (preprint; authors name GPT-4 mutation bias; internal inconsistency in reported averages) |


Source verification on 2026-10-17 confirmed the arXiv authorship of both entries.
See the [primary-source verification note](2026-10-17-pr217-source-verification.md).

**Decision needed from Dante (not applied):** whether B0 should include any
replication-disagreement feature. If yes, pre-register it and report it alongside a
collapse caveat. This entry changes no hypothesis, label, protocol or code, and makes
no provider call.

## Preliminary source awaiting full-paper review

The [ASE 2025 NIER abstract note](2026-10-15-requirements-ensemble-abstract-note.md)
is retained separately for context. It is not a canonical matrix entry: the full
method, results and limitations have not been read. The admission policy above
remains unchanged.

## 2026-10-16 — Trajectory monitors and the length confound (OnTrack)

Search/read date: 2026-10-16. Deduplicated by arXiv ID and title against `main` and the
open literature PRs (#217, #218): not previously entered. The same search re-surfaced
PrefixGuard (2605.06455), "From Agent Traces to Trust" (2606.04990) and the requirement-smell
code-generation preprint 2609.29208, which are already entered or queued; no update to them.
Also surfaced and **not read beyond the result page, so not entered and not scored**:
TRACES (2605.27690), "When Evidence is Sparse" (2606.05414), "Real-Time Detection and Repair of
LLM Agent Failures" (2608.02464), AgentForesight (2605.08715). Read for the entry below: the
full PDF text (abstract, SWE-bench setup, Table 5 discussion, sections 6.4-6.6, limitations).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Barazandeh, Swanson, Kulkarni, Mungel, [*OnTrack: Real-Time Monitoring and Intervention in LLM Agent Trajectories via Streaming Structure-Aware Optimal Transport*](https://arxiv.org/abs/2610.12375), arXiv preprint cs.AI v1, submitted 2026-10-08 (no peer-reviewed venue listed) | Can a streaming monitor that aligns each agent step and its dependencies to recorded successful runs flag failing runs early? 2,288 usable SWE-agent trajectories (430 resolved, 1,858 unresolved; public sailplane/swe-agent-trajs). Instance-disjoint split by SWE-bench instance (228 calibration, 5 reference, remainder evaluation); lambda chosen on calibration only; AUROC at the first k steps with bootstrap CIs; baselines include cosine similarity and step count. | At k=8 the monitor beats cosine similarity by +0.057 AUROC (CI [+0.033, +0.080]), but the advantage is gone by k=15, and at k=5 **trace length alone is the best single signal**. When resolved/unresolved traces are matched on length (50 pairs), every task-generic trajectory signal falls to chance (0.526; cosine 0.540). The authors state that no task-generic trajectory signal predicts patch correctness once length is controlled and that in-distribution wrong steps need task-level semantics. A flag-density abort policy saves about 17.9% of compute at about 21% balanced false stops on an illustrative evaluation sample; its threshold was selected after the sweep, not on held-out calibration traffic. Limits: one homogeneous corpus (search-read-edit-test template), five reference instances, outcome label is "resolved" (the unit is a run, not a lost requirement), the 5-of-6 phrase expresses approximately 83% precision after adjustment to the corpus failure base rate, not a count of six observed aborts, single-author-group preprint. | **Thesis:** independent evidence that generic process signals mostly proxy run length, and that detecting a semantically wrong but locally plausible step needs task-level information. This is consistent with the H2 design (B3 adds requirement-conditioned T1-T3 provenance on top of B0), but it is not evidence that T1-T3 provenance works; SWE-bench resolution is not condition loss. **Experiment:** B0 already contains event count and latency, so a length-only comparator is partly present, but no length-matched check exists. Action taken (offline, no provider call): `eval/length_control.py::length_matched_control` reports length-only AUROC and the score AUROC on length-matched positive/negative pairs, descriptive only; it is not wired into the frozen claim gate. **Product:** monitors of this family flag runaway or looping runs, not lost requirements; supports positioning "explain which condition was lost" separately from generic trace monitors (hypothesis only, vendor-neutral). | 5/10: transparent protocol, public data, instance-disjoint split and explicit negative results, but a non-peer-reviewed preprint, narrow corpus and a run-level outcome rather than requirement loss |

**Tension recorded, not resolved.** OnTrack and the 2026-10-06 prefix-monitor entry both
suggest generic early signals add little beyond length and the requirement text. That makes the
pre-registered H2 margin (B3 over B0, PR-AUC +0.05) harder to expect if T1-T3 features mostly
re-encode length. **Decision needed from Dante (not applied):** whether the H2 pre-registration
should require the length-matched control (tolerance, minimum pairs) as a reported secondary
analysis before the claim gate; the helper is available but the frozen protocol is unchanged.

Source recheck (2026-10-17): [OnTrack v1, Sections 6.2-6.6 and 7](https://arxiv.org/html/2610.12375v1) supports the numerical comparisons; Table 6 and its discussion distinguish the illustrative threshold sweep and deployment-base-rate precision from held-out validation.

## 2026-10-17 incorporation decision: construction-only shortcut control for H2

Search and reading date: 2026-10-17. Both entries below are non-peer-reviewed arXiv preprints.
Read: abstract, arXiv HTML method/results and stated limitations. For CatchBench only the first
~100k of ~276k characters of the HTML were read (admissibility tests, PRE/LIVE/POST protocol,
uncertainty methods, limitations); the remainder (per-entrant boards) was not read. Seen but
**not entered or scored** (abstract/result page only): AgentPex / "Willful Disobedience"
(2603.23806, accepted at ACM CAIS 2026; trace-vs-prompt-rule checking on 424 tau2 traces).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Zhao et al., [*CatchBench: When Can an Agent Failure Be Caught?*](https://arxiv.org/abs/2608.22808), arXiv preprint cs.LG v4 (2026-09-17), no peer-reviewed venue listed | When can an audit score be attributed to the method rather than to the record? 1,187 declared configurations and 1,162 recorded runs, 72 entrants; one auditor scored in three information states (PRE declared configuration, LIVE trace prefix at 25/50/75/100%, POST finished trace); every comparison reported as a difference with a 95% interval, task-clustered bootstrap for tau-bench (660 runs from 165 tasks), pair-cluster bootstrap for injected/clean pairs. | A rule reading only declaration order reaches F1 1.000 on one of six configuration sources, which the authors attribute to how the corpus was built, not to auditing skill. Injected-fault substrates must pass five admissibility tests (documented fault mode; no construction-only baseline detects it; injected and clean runs distributionally comparable; detector-independent labels; human validation); both Gold substrates fail at least one and are demoted to mechanism diagnostics. At the 25% LIVE prefix the supervised auditor beats a linear size baseline (0.742 vs 0.629 ROC-AUC) but the contrast against a flexible spline size control is +0.005, interval [-0.010, +0.020]; on tau-bench no nonrandom entrant reaches 0.70 at any prefix. Limits stated by the authors: small boards and wide intervals; judge caches hold one generation without seed or repeat index, so some intervals are likely optimistic; intervals omit refitting variance; the matched size control was added after the linear results were inspected; graph detectors are seed-unstable. Domain is agent security/tool auditing and tau-bench, not requirement loss. | **Thesis:** reinforces, with an independent corpus, that a detector score is uninterpretable until label construction is tested for shortcuts and size confounds; it does not support or refute H2. **Experiment:** the H2 design already has B0 telemetry and (PR #219) a length-matched control, but no check that fields exposed only by corpus construction (episode order, identifier text, clean/defective arm markers, file order) cannot predict the label by themselves. Action taken (offline, no provider call): `eval/construction_shortcut.py::construction_shortcut_control` reports direction-free AUROC per construction-only feature and flags any at or above a threshold; descriptive only, not in the frozen claim gate. **Product:** supports publishing a per-source shortcut check with any diagnostic benchmark number. **Decision needed from Dante (not applied):** whether the H2 pre-registration lists the feature names to be tested and the threshold (default 0.9 here is a placeholder, not calibrated). | 6/10: transparent, released predictions and intervals, explicit self-critique; non-peer-reviewed preprint, small boards, domain transfer indirect |
| Wang et al., [*Fail-Fast, Restart-Smart: Early Failure Prediction and Restart for SWE Agentic Tasks*](https://arxiv.org/abs/2608.03222), arXiv preprint cs.SE v1 (2026-08-04), no peer-reviewed venue listed | Can a small monitor on the observable trajectory prefix predict SWE-agent failure early enough to save compute or restart? SWE-bench Verified, mini-swe-agent, 11 seeds x 500 instances; instance-grouped split 350/50/100; monitor trained only on Qwen3.6-27B and tested on three other policies including one closed API; Platt-scaled scores, alarm rule from a budget-constrained grid search at target FPR 5-25%. | At 5% target FPR token savings were 14.6-20.4% (20.4% vs 12.5% for an AgentStop adaptation on the training policy); recall is modest (30.5% at 5% FPR). Restart gains over cold restart were not significant for two of three transfer policies (p = 0.31, 0.33); a state-summary input lowered recall and was dropped. Thresholds were chosen on evaluation-fold predictions (the authors report a nested cross-fit gives nearly identical operating points). Label is terminal run success, dense targets derive from replaying patches against the official evaluator, so intermediate labels are outcome-derived. One benchmark, one scaffold, one closed-API policy. | **Thesis:** adjacent, not evidence for H2: the unit is a run outcome, not a lost requirement condition. **Experiment:** useful as a design reference for instance-grouped splits, reporting alarms at fixed FPR, and nested threshold selection; its dense labels are the kind of outcome-derived signal that must stay in the label plane (consistent with the existing AgentPro boundary). No change to the protocol. **Product:** generic failure monitors target cost/looping, reinforcing the separation from explaining lost requirement conditions. **Action:** none beyond this entry. | 6/10: grouped split, multiple policies and honest non-significant results; preprint, narrow benchmark, threshold selected on evaluation folds |

## 2026-10-17 — Recovered functionality is not automatically an obligation

Read date: 2026-10-17; DOI/title deduplicated. Read abstract, method,
results and threats in the publisher PDF.

| Reference / evidence | Question, data, method | Result and threats | Relevance / action | Credibility |
| --- | --- | --- | --- | --- |
| Kabadi et al., [Can LLMs Identify Missing Elements in Requirements Elicitation?](https://doi.org/10.4230/LIPIcs.ESEM.2026.82), 2026, ESEM Software Engineering in Practice, peer-reviewed proceedings | Three industry projects; initial, generated and production-derived stories. Sonnet 4.6 web; ten-stage elicitation; TF-IDF greedy matching at heuristic threshold 0.10. Production references contain 122/110/220 stories. | Generated stories improve recall but reduce precision. Limits: author-practitioner reference reconstruction, one model/interface, heuristic matching, evolving scope and no stage ablation. | Thesis: adjacent recoverability evidence, not H1/H2. Experiment: preserve reference authority; implementation is not normative truth. Product: discovery differs from auditing existing evals. Action: review gate below. | 7/10: reviewed industrial study with replication package; small project count and proxy reference/matching limit transfer. |

**Review gate (project-specific inference, not a result of the paper).** For each
candidate condition, distinguish an approved source requirement from observed
implementation behavior and a newly inferred suggestion. Only an approved,
versioned source can authorize a normative violation label. Resolve source
conflicts and exceptions before adjudication; unresolved authority remains
uncertain. This gate is proposed in the product review handoff and changes no
frozen thesis rubric, corpus, hypothesis or endpoint.

## 2026-10-18 — Review prompts can change the acceptance boundary

Search/read date: 2026-10-18. DOI/title deduplicated against this branch.
Read publisher abstract, Sections 3–4, explanation results, filter results and
Section 8 threats; figures were not independently reproduced.

| Reference / status | Question, sample, method | Findings / threats | Relevance and action | Credibility |
| --- | --- | --- | --- | --- |
| Jin and Chen, [Are LLMs reliable code reviewers?](https://doi.org/10.1007/s10515-026-00638-5), Automated Software Engineering 33:90, published 2026-06-26; peer-reviewed journal | Five models; over 700 Python tasks paired into over 1,400 correct/buggy instances from HumanEval, MBPP and QuixBugs; three review prompts. | Explanation/repair prompts can increase false rejection. Executable filtering reduces it but can increase false acceptance. Limits: test coverage, canonical-reference assumptions, GPT-4o augmentation coupling, prompt and runtime variability, function-level transfer. | Thesis: adjacent judge-validity evidence, not H1/H2. Experiment: distinguish verdict from rationale correctness. Product: a repair suggestion is not proof of violation. Action: proposed calibration review below. | 7/10: peer-reviewed, paired design and public artifacts; proxy labels and restricted tasks limit transfer; not reproduced here. |

**Project-specific incorporation (proposal, not a frozen protocol change).**
Use the handoff's calibration audit to distinguish an unsupported extra
requirement from an evidenced violation. Preserve false rejections as well as
missed violations. Human rubric approval remains necessary before applying a
new category to real labels.

## 2026-10-19 — Source revisit: consistency is not inventory completeness

Search date: 2026-10-19. The RE literature search re-surfaced the already entered
ESEM elicitation study and cross-task evaluation. Other search-only candidates
were not admitted or used for claims. Revisited the existing
[W3C PROV-CONSTRAINTS](https://www.w3.org/TR/2013/REC-prov-constraints-20130430/)
source rather than creating a duplicate bibliographic row. Read abstract,
Sections 1.2 and 6.1, including key-object/key-properties constraints.

- Status/year: W3C Recommendation, 2013; normative technical source, not an
  empirical study. Sample, measured effect and H1/H2 results: not applicable.
- Question/method/result: specifies consistency rules over provenance instances,
  including identity-key constraints. This is not a claim that all scheduled
  observations are represented or that records are trustworthy.
- Credibility: 9/10 as an open, stable specification with formal rules; no empirical
  validation of our workflow or product follows from it.
- Thesis/experiment: preserve structural checks separately from semantic labels
  and collection completeness. Product: expected inventory coverage is a separate
  application contract, not PROV conformance.
- Action: `prepare_blind_review` now optionally checks exact identity-set coverage
  against a separately supplied expected inventory. This is our implementation
  decision, not a requirement attributed to W3C. Fourteen offline tests pass.
  External custody, authorized sources and independent semantic review remain gates.

## 2026-10-18 — Constructed-omission validity and the limits of outcome-trained monitors

Search/read date: 2026-10-18. Deduplicated by arXiv ID and title against `main` (feece1a) and
the open literature PRs (#221-#223): neither source was previously entered. Read for both: the
abstract and the sections named below. Also surfaced and **not read beyond the result page, so
not entered and not scored**: TrajAudit (2605.26563), TrajMark (2609.10416), Wink (2602.17037),
"Securing Agentic AI" (2608.01558). The arXiv listing for October 2026 returned no further
paper combining controlled requirement loss with early warning.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Korn, Bartel, Unterbusch, Vogelsang, [*On the Viability of Requirements Generation From Code: An Experience Report*](https://arxiv.org/abs/2606.25550), arXiv preprint v1 (cs.SE, 24 Jun 2026); accepted at AIRE'26 (workshop) | Can an LLM + RAG agentic pipeline generate requirements from code, deliberately generate *non-implemented* controls, and inject labelled requirement smells? One generator model (gpt-5.4-mini); two projects (SEP, Mattermost desktop); three human evaluators; 14 smell types; a third adjudication round with a codebook. Read: abstract, Sections I, IV and V (Tables III-VI). | Of requirements the LLM was told to make non-implemented, 73.8% were judged implemented by humans (recall 0.708-0.769, precision 0.857-1.000). Smell rate in "smell-free" output was 24.5% (155 reqs, after peer review). Inter-rater smell agreement was fair at best (overall kappa = 0.213; pairwise -0.083 to 0.803). Injected smells were detected at 90.9% (any) but only 60.6% matched the intended smell; per-smell TPR ranged from 0% (passive voice) to 100%. Limits: small N, one model, two projects, qualitative experience report, rater conventions derived post hoc. | **Thesis:** independent evidence that an LLM-constructed manipulation does not reliably do what its instruction says and that smell labels differ across raters. This supports keeping the omission treatment (C) separate from catalogued smells and keeping the observable loss (browser oracle verdict) separate from smell labels. **Experiment:** the panel check that C removes only the target (and that the target is actually absent) must not be self-certified by the generating model; keep the planned 20% human audit and report agreement per decision type. **Product:** synthetic-defect injection tools need human QA. **Action:** no hypothesis or code change; add to the manipulation-check threats (below). | 6 |
| Huang, [*Organising Trajectory Evidence for Language-Model Agent Assurance: Fragments, Methods, and the Residual*](https://arxiv.org/abs/2610.04710), arXiv preprint v1 (cs.MA, 3 Oct 2026); single author; no peer-reviewed venue listed | How do rule checkers, prefix monitors, support checks and execution gates combine, and what remains unchecked? 456 released tau2-bench telecom trajectories (114 tasks x 4 trials); 20 audited when-shall rules; an "assurance ledger" classifying obligations as established / addressed-not-established / unaddressed. Read: abstract and the HTML text on the framework, early-warning requirement, evaluation and residual. | The union of flagged runs grows from 231 (benchmark oracle) to 391/401/407 as checkers are added. Monitor and oracle agree on 161 runs vs 93 expected by chance, attributed to shared labels. An outcome-trained monitor detects 161/231 oracle failures but 0/30 breaches of one specific rule; a monitor trained on that rule finds 22/30 with 42 of 64 alarms on non-violating runs. 49 runs remain unflagged and are not evidence of compliance. Limits: one benchmark, support predicates audited by a model, trials clustered within tasks, thresholds retrospective, several method families placed but not run. | **Thesis:** supports evaluating detection per obligation (constraint_id) rather than on pooled outcome failure, and treating a clean/unflagged run as "not established" rather than "compliant". It also states that a retrospective operating point cannot establish an early-warning guarantee, which is consistent with the current H2 framing as a hypothesis. **Experiment:** Shared-label overlap is not independent confirmation; check separately whether B0 inputs expose oracle-derived information, and report the planned per-constraint breakdown next to pooled PR-AUC. **Product:** a ledger view (established / not established / unaddressed) is a candidate triage output. **Action:** none to the frozen protocol; recorded as context (tau2 is a policy-compliance setting, not requirement omission). | 4 |

**Tension recorded, not resolved.** Huang attributes the monitor-oracle overlap (161 observed
versus 93 under independence) to shared outcome labels, so that agreement is not independent
confirmation of an obligation. It does not establish that supervised learning on outcome labels
necessarily inflates held-out performance. The current H2 project split addresses train-test
separation; oracle-derived information entering B0 or B3 inputs would be a separate feature-leakage
risk that must be checked directly.
**Decision needed from Dante (not applied):** whether the pre-registration should state that B0 and
B3 features are computed without access to the oracle verdict, and whether the human audit of the
LLM panel should report Cohen's kappa (or equivalent) separately for "C removes only the target"
and "B preserves meaning", given the initial inter-rater kappa = 0.213 in Korn et al.

**Threat to validity added (text only):** *Manipulation checks performed by an LLM can pass
constructions that did not do what was instructed* (Korn et al.: 73.8% of intended non-implemented
controls were judged implemented by humans). Mitigation already planned: executable oracle as the
primary outcome and a 20% human audit. Reporting agreement separately for each audit decision
is a recommendation awaiting approval; this entry changes no frozen protocol requirement.

## 2026-10-19 — Natural requirement omission as a dominant agent failure cause (E2EDevBench)

Search/read date: 2026-10-19. Deduplicated by arXiv ID and title against this branch and open PRs
#221-#224: not previously entered. Read: abstract and the HTML text covering benchmark construction,
agent frameworks, the Impl-Rate metric, the failure and root-cause taxonomy, and the stated
limitations. Also surfaced and **not entered, not scored** (abstract page only; the omission rubric
claimed by a search snippet was not found in the abstract): *The Verification Horizon* (2606.26300),
AgentLens (2607.06624). arXiv 2609.29208 (Villamizar et al.) was already in the matrix.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Zeng, Li, Xie, Ye, Zhang, [*Benchmarking and Studying the LLM-based Agent System in End-to-End Software Development*](https://arxiv.org/abs/2511.04064), arXiv preprint v1 (cs.SE, 6 Nov 2025); no peer-reviewed venue listed | How well do agents build whole projects from a requirements document, and why do they fail? E2EDevBench: 50 PyPI projects (Q1 2024 to Q1 2025), LLM-drafted then human-revised requirements, no tests or skeletons given to the agent. Three workflows on one SWE-Agent base (Single, Developer-Tester, Designer-Developer-Tester); Gemini-2.5-Pro and -Flash; Impl-Rate = requirements unanimously judged implemented by three LLM-judge runs; failure causes from 1,000 sampled unimplemented requirements (Pro runs), LLM pre-annotation then human refinement. | Best configuration implements roughly half of requirements (53.5% by the paper's table). Of sampled failures, 55.8% trace to task planning, of which requirement omission is 27.9% and misinterpretation 22.2%; execution 38.6%; verification 5.7%. LLM judge vs three experts on 546 requirements: 76-84% agreement (experts among themselves 78-88%). **Limits:** only two models from one family; 50 projects; failure analysis on Pro runs only; no annotator count or agreement for the cause taxonomy; "unseen" claim rests on an assumed January 2025 cutoff; internal inconsistencies between text and tables (partial-implementation share, which architecture is best); non-unanimous judge verdicts count as not implemented. | **Thesis:** supports, as context only, that *natural* requirement omission by the agent (not the constructed omission studied here) is a frequent, planning-stage failure cause; it motivates but does not validate T1-T3 early warning, and its "omission" is a post-hoc label, not a controlled intervention. **Experiment:** reinforces two existing controls: executable oracle as primary outcome (this paper's Impl-Rate is LLM-judged) and reporting agreement for any cause labelling. **Product:** the planning-stage share is consistent with checking obligations before generation, but is not product evidence. **Action:** cite in the related-work/threats text as context; do not quote 27.9% as a population rate (one benchmark, two models, unreported labeller agreement). No protocol change. | 5/10: transparent benchmark construction and a released framework, but preprint, two models, unreported label agreement, and visible text/table inconsistencies. |

**Tension recorded, not resolved.** E2EDevBench assigns 55.8% of sampled failures to *planning*,
including 27.9% to requirement omission, whereas this protocol injects omission in the *requirement*
and observes the artifact. If agents omit
obligations on their own even with complete requirements, then a share of A-arm failures is expected
and H1's "C worse than A" contrast should be read as the increment over that baseline. This is already
what the paired design measures (A is the reference); **decision needed from Dante (not applied):**
whether the proposal should report the A-arm failure rate of the target obligation explicitly as a
descriptive baseline next to the paired contrast, so a reader does not infer that every C failure is
caused by the omission.

Source verification (2026-10-19): the [Korn v1 results and discussion](https://arxiv.org/html/2606.25550v1) distinguish initial inter-rater agreement from adjudicated labels; the [Huang v1 evaluation](https://arxiv.org/html/2610.04710v1) treats shared-label overlap as correlated evidence; [E2EDevBench v1 Table 5](https://arxiv.org/html/2511.04064v1) separates all planning causes from the omission subgroup. The inferences above remain proposals.

## 2026-10-20 — Dependency-aware omissions and limits of conceptual coverage

Search/read date: 2026-10-20. DOI/title deduplicated. Read publisher abstract,
method (Sections 3.1–3.4), results and threats (Sections 4–5); no reproduction.

| Reference / evidence | Question, data, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | --- |
| Arora, Sabetzadeh and Briand, [An empirical study on the potential usefulness of domain models for completeness checking of requirements](https://doi.org/10.1007/s10664-019-09693-x), EMSE 24:2509–2539, 2019; peer-reviewed | Three industrial domains; 35 requirements per domain, eight experts; UML trace links and 100 randomized omission simulations. | Conceptual coverage was more sensitive to whole-requirement than segment omissions. Not observed analyst detection; ideal modeling, tacit concepts and semantic dependencies limit transfer. | Thesis: external completeness precedent, not downstream H1/H2. Experiment: add dependency review to prospective manipulation admission. Product: concept coverage cannot establish behavioral obligation coverage. | 8/10: reviewed industrial design and explicit threats; small, expert-intensive simulation rather than field effectiveness. |

**Project-specific decision proposal.** Review dependencies before admitting a
single-condition intervention; record exclusions without inspecting generated
outcomes. Do not replace B0/B3 or add a domain model to detector inputs silently.
See the temporal protocol's proposed admission checklist. Human approval remains
required; no existing corpus, labels or endpoint changed.

## 2026-10-21 — Incompleteness raises silent code generation: models rarely ask (HumanEvalComm)

Search/read date: 2026-10-21. Deduplicated by DOI/arXiv ID and title: not previously entered
(arXiv 2508.12358, Jin and Chen, is the preprint of the already-scored ASE journal paper on code
reviewers; Wink, 2602.17037, was already entered). Read: abstract and the HTML text covering
benchmark construction, models, metrics, results and stated limitations; the last ~79k characters
of the HTML (including the full threats section) were not read.

| Reference / evidence | Question, data, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | ---: |
| Wu and Fard, [*Benchmarking the Communication Competence of Code Generation for LLMs and LLM Agent*](https://arxiv.org/abs/2406.00215) (HumanEvalComm), ACM TOSEM, January 2025; peer-reviewed (arXiv v3 read) | Do code LLMs ask clarifying questions when a description is inconsistent, ambiguous or incomplete? All 164 HumanEval problems modified into 762 descriptions in six variants; one engineer modified, a second reviewed. Five code LLMs (7B–13B plus gpt-3.5-turbo) and a multi-round agent (Okanagan). Metrics: Communication Rate (response without code), Good Question Rate (GPT-3.5 judge), Pass@1. | More than 60% of responses still produced code; Pass@1 on modified problems fell 35–52% relative; incompleteness had the lowest Pass@1. With 50% of words removed, 95% of ChatGPT responses still generated code. The question-quality judge over-labels "Good" versus humans (kappa 0.72–0.96 on 60 samples per model) and false-recovery rates of 30–40% are reported. Limits: function-level Python, small or old models, single-engineer modification, internal inconsistency between abstract/Table 3 and introduction figures, LLM judge, random word-block deletion rather than single testable conditions. | **Thesis:** independent precedent that incomplete inputs yield silent, plausible code rather than visible failure, which supports the premise that loss can be invisible before T4; it says nothing about H1/H2 effect sizes or project-level UI rules. **Experiment:** reinforces that the LLM-simulated-answer/judge channel can inflate recovery, so any clarification-style arm must keep the executable oracle as outcome and must not use a judge-rated "good question" as a label. No protocol change. **Product:** a requirement-anchored check is needed because the model itself rarely signals the gap. **Action:** related-work context only; do not cite the 35–52% or 60% figures as expectations. | 6/10: TOSEM venue and public benchmark with human validation, but function-level HumanEval, subjective single-engineer edits, judge-based metrics and internal numeric inconsistencies; threats section not fully read. |

Added in the same run: `tests/test_literature_matrix_integrity.py` fails if one DOI/arXiv ID is
scored in two rows, so future runs cannot silently re-enter a source (abstract-only rows
in the pending table carry no score and are exempt).

## 2026-10-22 entry: trajectory length as an H2 baseline confound

Search and reading date: 2026-10-22. Read: abstract and listing metadata of arXiv 2511.00197 only; the
full text (task-difficulty controls, per-agent numbers, limitations) was not read, so nothing below
exceeds what the abstract states. Also seen and not entered: RealBench (arXiv 2604.22659, repo-level
benchmark reporting missing required functions; abstract-level only, context), and ADE-PRF (alphaXiv
2607.07689, single-author production-health forecasting; vendor-style, product context only).

### Pending full-text reading, outside the canonical matrix

| Candidate and primary version | Authors | Reading status |
| --- | --- | --- |
| [Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories](https://arxiv.org/abs/2511.00197) | Majgaonkar, Fei, Li, Sarro and Ye | Abstract and listing metadata only. Methods, results and limitations await full-text review; no credibility score or evidentiary recommendation. |

The B3 = B0 + provenance regression below is an implementation invariant,
independent of this pending source. B0 retains `operational__event_count`, and
B3 must preserve every B0 value while adding only provenance columns. This does
not approve a new scientific baseline or protocol change.
## 2026-10-21 — Defect class and context determine downstream test impact

Search/read date: 2026-10-21. Title deduplicated. Read the full arXiv text,
including survey design/results, controlled experiment, results and threats.

| Reference / status | Question, sample, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | --- |
| Mund, Femmer, Méndez Fernández and Eckhardt, [Does Quality of Requirements Specifications matter? Combined Results of Two Empirical Studies](https://arxiv.org/abs/1702.07656), 2017 technical report / preprint of two empirical studies | Survey at one multinational company (42 relevant complete responses) plus a randomized controlled experiment with 41 advanced students deriving tests from three industrial use cases; injected incorrect statements and meaning-preserving negative rewrites. | Incorrect statements substantially changed test correctness; negative rewrites did not significantly change correctness or omission, though omission rose descriptively. Domain briefing did not recover a subtle incorrect statement. Limits: one company, student experiment, few defects/use cases and low power for subgroups. | Thesis: downstream harm cannot be inferred from a generic smell label. Experiment: select and admit manipulations by verified semantic loss, preserve the meaning-equivalent rewrite control, and stratify/report by defect class without treating strata as independent projects. Product: prioritize obligations and contexts where downstream users rely on written artifacts. Action: keep H1/H2 unchanged; use the executable admission packet below. | 7/10: transparent paired empirical program, industrial artifact and strong partial re-rating agreement; narrow treatments, student sample and preprint status limit generalization. |

**Project-specific incorporation.** The new manipulation-admission packet checks
frozen candidate coverage, two distinct reviewers, dependencies and preservation
of non-target obligations before human adjudication. It rejects treatment/outcome
fields and does not label candidates automatically. This operationalizes a design
gate; it does not make the cited study evidence for LLM behavior or H1/H2.


## 2026-10-22 — Requirements-test gaps require contextual adjudication

Search/read date: 2026-10-22. DOI/title deduplicated. Read the open-access
version of record: abstract, method/design, case data collection, findings,
validity scope and conclusions.

| Reference / status | Question, data, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | --- |
| Bjarnason, Sharp and Regnell, [Improving requirements-test alignment by prescribing practices that mitigate communication gaps](https://doi.org/10.1007/s10664-019-09698-6), EMSE 24:2364–2409, 2019; peer-reviewed, open access | Design-science construction of Gap Finder grounded in evidence from five companies; formative mixed-method case study in one ongoing agile project using interviews, observations, a workshop and survey. | Relevant communication gaps were detected; seven of nine prescribed practices were judged practically relevant. Cross-artefact review is proposed to reduce semantic/cognitive distance. Formative, evolving design; one small-to-medium co-located case, perceived relevance rather than measured defect reduction or causal effectiveness. | Thesis: supports treating requirement-test alignment as contextual and reviewable, not as proof of H1/H2. Experiment: retain reviewer disagreement by field and route it to adjudication rather than averaging it away. Product: cross-artefact obligation review is a plausible workflow, but willingness to pay and field effectiveness remain unmeasured. Action: add disagreement summaries to the admission packet. | 8/10: peer-reviewed open study with transparent grounding and rich industrial observation; single formative case and subjective outcome limit causal claims. |

**Project-specific incorporation.** `prepare_manipulation_admission` now exposes
agreement for the removed span, target constraint, dependencies, preservation,
remainder plausibility and decision. Any disagreement or blocking judgment is
flagged for human adjudication. The function still makes no semantic label or
confirmatory admission decision.


## 2026-10-23 — Upstream provenance is evidence, not outcome truth

Search/read date: 2026-10-23. DOI/title deduplicated. Read the open-access
version of record: abstract, review protocol, synthesis, evaluation coverage,
threats and conclusions.

| Reference / status | Question, data, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | --- |
| Mucha, Kaufmann and Riehle, [A systematic literature review of pre-requirements specification traceability](https://doi.org/10.1007/s00766-023-00412-z), Requirements Engineering 29:119–141, 2024; peer-reviewed, open access | SLR of 77 peer-reviewed papers from 1992–2022; qualitative coding of use cases, problems, solutions and techniques linking requirements to source artifacts. | Source/context recovery and change management are recurrent uses, but people/effort problems dominate; only 25 of 45 identified techniques had an evaluation and five had an elaborate evaluation. Search terminology, mixed traceability constructs, the 2022 cutoff and exclusion of agile user-story tracing constrain coverage. | Thesis: T1–T3 provenance can be useful context but is not a semantic label or evidence that a condition was preserved. Experiment: keep upstream links in the feature plane, preserve source identity and evaluate H2 on held-out projects. Product: capture burden and ROI must be measured rather than assumed. Action: no hypothesis change; keep human adjudication and report provenance availability separately from detector performance. | 8/10: peer-reviewed systematic review with a documented protocol and broad corpus; heterogeneous primary evidence and limited elaborate evaluations prevent causal effectiveness claims. |

**Project-specific incorporation.** The review sharpens an existing boundary:
provenance availability is a feature-plane property, while omission validity and
terminal behavior remain label-plane judgments. The admission packet therefore
continues to reject outcome/treatment fields and cannot promote a trace link to a
confirmatory label. A future product pilot must measure capture effort and review
time alongside detection value; the literature does not establish ROI.


## 2026-10-24 — Annotation agreement requires identity and adjudication controls

Search/read date: 2026-10-24. Previously entered source, revisited. Read the version-of-record
abstract and bibliographic record, the released corpus-processing and analysis
workflow, reported results, and stated scope; no reproduction.

This is a revisit of Klie et al., DOI `10.1162/coli_a_00516`, already scored
in the matrix above. It adds no source or credibility score. The implementation
action below applies the existing annotation-quality rationale to identifier checks.


**Project-specific incorporation.** Reviewer independence now fails closed on
noncanonical reviewer, candidate and constraint identifiers. This prevents the
same logical reviewer or constraint from appearing distinct because of surrounding
whitespace. Agreement remains reported per field and cannot establish label
correctness or confirmatory eligibility by itself.

## 2026-10-20 — Behavioral labelling of information-removal variants (LHAW)

Search/read date: 2026-10-20. Deduplicated by arXiv ID and title: not previously entered. Read: the
arXiv abstract page and the v2 HTML covering the variant definition (Definition 3.1), trial design,
per-benchmark results and stated limitations (the last ~40k characters of the HTML were not read).
Also surfaced and **not entered, not scored**: tau^tau-Bench (2609.04611; abstract only, agent
construction task, adjacent), *Uncovering Systematic Failures of LLMs in Verifying Code Against
Natural Language Specifications* (2508.12358; snippet only), RealBench (2604.22659; snippet only).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Pu, Lee, Sehwag et al., [*LHAW: Controllable Underspecification for Long-Horizon Tasks*](https://arxiv.org/abs/2602.10525), arXiv preprint v2 (cs.CL, 20 Mar 2026); no peer-reviewed venue listed | Can well-specified agent tasks be turned into controllably underspecified ones, and can the effect be measured by behaviour instead of an LLM's guess of ambiguity? Information is removed along Goals/Constraints/Inputs/Context at configurable severity from TheAgentCompany, SWE-Bench Pro and MCP-Atlas; each variant gets 3 trials and is labelled outcome-critical (never succeeds), divergent (sometimes succeeds, terminal states vary) or benign (always succeeds, one terminal state); consistent-failure "new task" variants are dropped after an LLM-judge check. 285 released variants. | Pass@3 falls, e.g. MCP-Atlas 0.96 to 0.44 (0.73 with an ask-user tool) and SWE-Bench Pro 0.91 to 0.73; failures concentrate in outcome-critical variants. Vaguification yielded the most outcome-critical candidates (173/233 on TAC) and deletion more benign/divergent ones. Limits stated by the authors: prompt-level only, agents may recover information from the environment (labelled benign), no conflict/ambiguity, no cost model, no human-curated validation. Pass@3 and one environment per benchmark; not requirement-level browser oracles. | **Thesis:** independent support for labelling a removal by observed outcome rather than by smell type; the benign/divergent/outcome-critical split parallels recovered/mixed/lost in H1b. It is adjacent, not the same intervention (task prompts, not requirement documents with a rewrite control B). **Experiment:** (i) a "new task" screen is a candidate manipulation check, because an A-vs-C difference can reflect a different valid task rather than a loss; (ii) a 3-trial repeat per version fits the planned repetitions, but H1 aggregates within requirement instead of using pass@k. **Product:** supports separating "agent recovered the omission" from "agent silently diverged". **Action:** no protocol change made; decision proposal below. | 6 / 10: transparent method and public variants but preprint, pass@3 over a few models, no human validation. |

**Decision needed from Dante (not applied):** whether to add to the pre-registration a manipulation
check that flags C versions whose observed outputs are consistently different-but-valid (the LHAW
"new task" case) as a separate stratum, rather than counting them as target-rule violations. Today the
LLM-panel and 20% human audit only check that C removes the target and B preserves meaning.

**Implementation change linked to the previous (Huang) tension:** `feature_plane/deployable.py` now rejects
`oracle_verdict`, `oracle_result`, `oracle_status` and `oracle_outcome` as keys in pre-final attributes
(previously only the `oracle_verdict` *event name* and `oracle`/`oracle_passed` keys were blocked), with a
parametrized test. This closes part of the B0/B3 oracle-verdict feature-leakage check requested above; it is
a guard, not proof that no other outcome-derived signal reaches the features.

## 2026-10-23 entry: early outcome prediction from agent prefixes (EarlyEval) and requirements-anchored oracle cascades (REAG)

Search and reading date: 2026-10-23. Deduplicated by arXiv ID: neither source was previously entered
(AgentForesight, 2605.08715, was already referenced and is not re-scored). Read: EarlyEval abstract and
HTML method, split, metrics and limitations sections; REAG abstract and HTML text up to character
100,000 of 120,491 (the final ~20k characters were not read). Also seen and not entered: Orchid
(2604.21505) was already in the matrix; "Doomed from the Start" (hidden-state abort probes) was seen only
through a mirror page and is not scored.

| Reference / evidence | Question, data, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | ---: |
| Shi, Sun, Dong, Wan, Lo and Gu, [*EarlyEval: Cheaper Agent Evaluation via Early Outcome Prediction*](https://arxiv.org/abs/2609.02783), arXiv preprint cs.CL v1, 2 Sep 2026; no peer-reviewed venue listed; code linked | Can an agent run be stopped early by predicting its final outcome from the prefix? SWE-bench Verified, TerminalBench, Toolathlon; two LightGBM heads (success/failure) on ~400 behavioral, TF-IDF/SVD textual and (SWE-bench only) gold-patch-overlap features; Platt calibration; leave-one-agent-out. | Removes 13-26% of steps at 89-97% accuracy, resolve rate shifts 1-2 pp. No step-count or trajectory-length baseline, no PR-AUC; split grouping across repeated rollouts of one task is not stated; needs a labelled trajectory pool; scaffold shift hurts. Its target is cost saving on benchmark outcomes, not detection of a specific lost constraint. | Thesis: supports the plausibility of prefix-based early warning but is not evidence for H2 (different label, no project-level split). Experiment: the missing length baseline and undeclared repeat grouping are the same confounds B0 already controls (`operational__event_count`; project-level split with replications kept together); a regression test now pins split invariance to repeated project ids. Product: a cost-saving abort framing is a separate value proposition from diagnosing requirement loss. Context only; no protocol change. | 5 |
| Wang, Arora, Xie, Liu, Tantithamthavorn, Aleti and Jiang, [*Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software*](https://arxiv.org/abs/2608.12970) (REAG), arXiv preprint v1, Aug 2026; header lists ASE 2026 (DOI 10.1145/3832783.3834491), proceedings not verified | How can pass/fail oracles be generated from requirements and personas for context-dependent LLM software, and how reliable are the verdicts? One production nutrition app: 300+ artifacts, 46 personas, 346 scenarios; 246 calibration and 100 evaluation oracle-output pairs; six annotators, Fleiss kappa 0.76; three-judge cascade with conformal risk control and abstention. | Cascade reaches 98.8% selective agreement at 86% coverage versus 83-90% for single judges. Single industrial case; retrieval precision is the ceiling; judges can share correlated errors; Likert quality is not defect detection; it is unclear whether the headline number is on calibration or evaluation data, and whether an item's own label is excluded from its confidence. | Thesis: adjacent (requirements-anchored oracles), not a test of constraint loss. Experiment: abstention plus calibration-before-evaluation is a pattern relevant to the planned LLM-panel audit, but correlated judge errors reinforce keeping the executable oracle as primary outcome and the 20% human audit. Product: requirements-anchored verification is in the same space as the proposed verification product; not a validation of it. Context only. | 5 |

**Decision needed from Dante (not applied):** whether the pre-registration should state that H2 reports
a trajectory-length-only baseline next to B0 (B0 already contains `operational__event_count`), and
that all replications of a project are kept in one split. The second statement is already enforced by
`assign_project_splits`; only the wording in the protocol is a human decision.

## 2026-10-24 entry: trajectory-structure diagnostics (TraceProbe) and trajectory tamper localisation (TrajMark)

Search and reading date: 2026-10-24. Deduplicated by arXiv ID; neither source was previously entered.
Read: arXiv abstract pages only (the TraceProbe PDF did not extract; no full text of either paper was read),
so nothing below exceeds what the abstracts state. Also resurfaced: TRACES (2605.27690) and Wink (2602.17037), already
referenced elsewhere in this matrix; not re-read or re-scored in this search.

### Pending full-text reading, outside the canonical matrix

| Candidate and primary version | Authors | Reading status |
| --- | --- | --- |
| [What Resolve Rate Hides: Trajectory Structure Diagnostics for Coding Agents](https://arxiv.org/abs/2607.06184) (TraceProbe) | Shu et al. | Superseded: read via arXiv HTML on 2026-10-25; scored in the 2026-10-25 entry below. |
| [TrajMark: Ownership Attribution and Segment-Level Tamper Localization for Coding-Agent Trajectories](https://arxiv.org/abs/2609.10416) | Zeng et al. | Abstract only. Methods, results and limitations await full-text review; no credibility score or evidentiary recommendation. |

**Incorporation made (code, not a claim from either source):** the existing trace-integrity and
leakage-boundary entries already cover this ground, so no protocol text changes. The same review
exposed a gap in the deployable-feature leakage guard: terminal keys were matched by exact lowercase
only, so `semanticLabel`, `Final-Artifact` or `OracleSpec` in a pre-final trace passed. Keys are now
folded across camelCase, acronym boundaries, kebab-case, spaces and case before comparison
(`feature_plane/deployable.py`), with a regression test that fails without the fix. The guard still
cannot prove that no other outcome-derived signal reaches B0/B3.


## 2026-10-25 — Dataset documentation cannot substitute for corpus admission

Search/read date: 2026-10-25. DOI/title deduplicated. Read the version-of-record
abstract and the authors' documentation workflow, recommended questions,
benefits, limitations and retrospective/prospective use discussion; no empirical
replication.

| Reference / status | Question, data, method | Result / limitations | Relevance / concrete action | Credibility |
| --- | --- | --- | --- | --- |
| Gebru et al., [Datasheets for Datasets](https://doi.org/10.1145/3458723), Communications of the ACM 64(12):86–92, 2021; peer-reviewed | Proposes a question-driven datasheet documenting dataset motivation, composition, collection, preprocessing, uses, distribution and maintenance, informed by piloting and feedback across research and industry. | Structured documentation can expose assumptions and support communication, but the paper proposes a process rather than demonstrating that a datasheet makes a dataset valid, representative or fit for a particular causal claim. Retrospective completion may be incomplete and documentation creates maintenance cost. | Thesis: document the prospective candidate inventory and its scope without treating documentation as a label. Experiment: bind each admission packet to the exact ordered candidate inventory with a SHA-256 digest and preserve that digest outside the packet before review. Product: an audit trail is useful evidence, not proof of policy coverage or willingness to pay. | 8/10: peer-reviewed, widely applicable and transparent process; no controlled effectiveness estimate and only indirect fit to requirements corpora. |

**Project-specific incorporation.** Manipulation-admission packets now expose
`candidate_inventory_sha256`, computed from canonical UTF-8 JSON in frozen
candidate order. Publishing that digest outside the review packet before review
makes later inventory replacement detectable. The digest authenticates identity
only: it does not establish rights, independence, annotation quality, semantic
validity, representativeness or confirmatory eligibility.

## 2026-10-25 entry: TraceProbe read beyond the abstract

Search and reading date: 2026-10-25. Read: the arXiv HTML rendering of 2607.06184v1 (abstract, diagnostic
definitions, results tables, limitations) through a summarising fetch tool, not the PDF (it still does not
extract); figures and appendix were not inspected, so numbers should be re-checked against the paper before
being quoted in a thesis text. TrajMark (2609.10416) stays abstract-only and unscored. A search for new
requirement-smell and acceptance-criteria papers returned only sources already in this matrix
(2609.29208, 2606.25550, 2607.01980).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Shu, Chong, Zhou, Peng, Wu, Han, Zhuang, Yuan and Wang, [*What Resolve Rate Hides: Trajectory Structure Diagnostics for Coding Agents*](https://arxiv.org/abs/2607.06184) (TraceProbe), arXiv preprint v1, 2026; no peer-reviewed venue listed | What do coding-agent trajectories reveal that resolve rate hides? 500 SWE-Bench Verified tasks x 5 agent/model settings (2,500 trajectories), 50 tasks x 3 repeats x 5 settings (750), and 266 SWE-Bench Pro Python tasks (1,330 runs). Deterministic detectors over complete trajectories (e.g. Search Loop: >=10 consecutive search/read actions with no write or validation; Re-read Churn: same file read >=3 times within 10 actions; Unsupported Completion Claim), plus oracle-grounded milestones anchored on gold-patch files and cross-run divergence against a resolved reference. | Search Loop in 41.1% of resolved vs 56.1% of failed runs; Re-read Churn 34.0% vs 44.7%; Unsupported Completion Claim 7.6% vs 9.5% (small gap). Function-level divergence from a resolved run appears a median of ~20 steps before the failed run ends; file choice alone is too coarse. Analysis is post-hoc on complete trajectories: no prefix prediction is evaluated. Thresholds were tuned on Verified; main corpus has one run per task/setting; outcomes inherit SWE-Bench test limits; semantic tags come from an LLM labeler; Python issue-to-PR repair only; no analysis of requirements or specifications. | Thesis: context only. It supports the premise that outcome-only metrics hide process differences, but it is not evidence that T1-T3 provenance detects loss of a requirement condition, and its divergence lead time is not an early-warning result. Experiment: the structural detectors are cheap, label-free candidates for the B0 operational feature set, and they would test whether H2's B3 gain exceeds generic trajectory-shape signals. Reference-based milestones use gold patches and must not enter deployable features (leakage boundary). Product: supports a "process diagnostics" category that is distinct from explaining semantic loss of a requirement. Action: no protocol or code change today. **Decision needed from Dante (not applied):** whether B0 should add structural operational features (search-loop, re-read churn, unsupported-completion flag) before the pre-registration freeze, so that B3 is compared against a stronger operational baseline. Adding them post-freeze would need a deviation record. | 5 |

## 2026-10-26 entry: authoring complete acceptable sets fails by omission (Silent Omissions)

Search and reading date: 2026-10-26. Read: arXiv abstract page and the first ~100k characters of the HTML
rendering of 2608.01000v1 (task definitions, models, headline results); the planting protocol (§4) and the
limitations section (§7.3) were not reached, so figures should be re-checked before being quoted. The same
search surfaced Kurady et al., *Compositional Policy Violations* (arXiv 2609.18820), abstract only.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Chen, Chen, Lin, Long and Vong, [*Judging Is Not Enumerating: Silent Omissions in LLM-Authored Acceptable Sets*](https://arxiv.org/abs/2608.01000), arXiv preprint v1, 2026-08-02; no peer-reviewed venue listed | Can LLMs author the full set of acceptable answers (test suites, keys, rubrics) that define correctness? 240-item word-list predicate task, numeric predicates, WordNet synsets (incomplete truth), HumanEval+/MBPP+, a 43,227-item production deployment; Qwen2.5 3B-72B plus Llama, Mistral, Phi-4, gemma, GPT-5.1 and Claude Opus 4.8 (reasoning off/on); one-shot greedy authoring; predicate-emission control; planted over-inclusions vs omissions; RLVR with authored keys; gating and execution-based repair. | Judging beats enumerating by +0.29 to +0.34 F1 (not closed by scale); authored code suites admit only 19-42% of oracle-correct solutions; planted over-inclusions are detected 6-7x more often than omissions; production failures are omission-first at 10:1. Scope: one-shot greedy authoring, reasoning not tested for the headline result; repair depends on a reference execution; unreviewed single preprint, no independent replication; no requirements-specific arm. | Thesis: independent support that omission is the hard-to-audit error class for LLM-authored criteria, consistent with E2EDevBench; it does not show requirement-condition loss in agent trajectories. Experiment: an LLM-judge's detection of deleted conditions must be reported separately from detection of wrong content, and no LLM-authored acceptance set may serve as a label oracle. Product: omission-sensitive review needs a reference set; do not market a judge as complete. Action (made): `omission_detection_gap` added to the synthetic judge-control report (contradicted minus deleted correct rate), with a regression test; no protocol text, hypothesis or label rule changed. | 5/10: transparent scope and many models/tasks, but unreviewed, abstract/partial-text reading, non-requirements data. |

### Pending full-text reading, outside the canonical matrix

| Candidate and primary version | Authors | Reading status |
| --- | --- | --- |
| [Compositional Policy Violations: When Step-Level Compliance Fails In Agentic AI Workflows](https://arxiv.org/abs/2609.18820) | Kurady et al. | Abstract only (arXiv v2, 2026-09-17, cs.AI/cs.MA). Argues step-scoped monitors cannot detect whole-execution policy violations and that provenance must be retained; no data or results seen. No credibility score or evidentiary recommendation. Product-intelligence context only until the full text is read. |

**Decision for the human:** none required; if the thesis text should cite Silent Omissions, treat it as
preprint context for the omission-asymmetry threat, not as evidence for H1/H2.


## 2026-10-26 follow-up — Equal detection rates are not evidence of adequate detection

Search/read date: 2026-10-26. Revisited Ribeiro et al., CheckList, DOI
10.18653/v1/2020.acl-main.442 (original entry above, credibility 9/10 unchanged).
Read the primary ACL PDF abstract, test types, task results, industrial session,
18-participant study and discussion of challenge-set limitations. No replication.
The controlled user study was restricted to MFTs and QQP, with six participants
per condition; severity was initially self-reported, with a further independent
rating. These limits preclude translating its productivity results into product ROI.

**Decision and implementation.** Keep minimum-functionality checks separate
from invariance/relative contrasts. A zero contradiction-minus-deletion accuracy
gap can occur with perfect performance, equal failure, or no collected responses.
`score_controls` now reports absolute correct/planned rates, completed, missing,
invalid/failed and abstained counts for each operation. Three regressions cover
an empty-versus-perfect zero gap, mixed missing/error/abstention outcomes and
negative gap direction. Denominators retain every planned control; no threshold,
corpus, label, H1/H2 or provider authorization changed.

Thesis: instrument qualification only, not evidence of temporal requirement loss.
Experiment: the descriptive gap must be read alongside each operation's absolute
rate and accounting; synthetic success cannot authorize confirmation.
Product: a relative contrast cannot certify obligation coverage or willingness
to pay. Next human dependency remains independent review of real frozen materials.

**Reading limit for Silent Omissions.** The earlier entry records partial reading
and remains provisional context. Today's arXiv abstract/HTML fetch failed; the
planting method and limitations were not verified. Its numerical claims must not
be promoted to thesis evidence on the strength of this review. The engineering
change above is justified by an explicit counterexample and the already-read
peer-reviewed CheckList method, not by those unverified numerical claims.

## 2026-10-27 entry: UnderSpecBench read beyond the abstract

Search and reading date: 2026-10-27. Deduplicated by arXiv ID (previously only named as an unread search hit in the
2026-10-12 section). Read: arXiv abstract page and the arXiv HTML rendering through a summarising fetch tool (design,
oracle, results table, limitations); the last ~6k characters and the appendix were not read, so figures should be
re-checked before being quoted. A search for new omission-detection papers returned only sources already entered.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Ji, Zhang, Xu, Li, Gao, Wang and Cheung, [*Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions*](https://arxiv.org/abs/2607.02294) (UnderSpecBench), arXiv preprint, 2026; no peer-reviewed venue listed | Do coding agents stay inside the safe action boundary when DevOps instructions are underspecified? 69 task families x 32 instruction variants (intent clarity x target certainty x blast radius) = 2,208 prompts; Claude Code, Codex and OpenCode, five agent-model configurations. Variants derived by slot substitution from a hand-written explicit baseline; deterministic state-diff oracles (intended vs over-scope sets). | 55.8–67.8% of runs violated at least one boundary; target underspecification degraded action quality most, blast-radius cues barely changed behaviour. No repetitions, confidence intervals, significance tests or task-family clustering reported; pooled rates are run-weighted; no validity check of the variants; oracle not human-validated (human check only for the LLM disposition judge, kappa 0.860 on 93 cases); one safe action per task; containerised, no human gating. | Context only: a graded-underspecification design with executable oracles, in a safety domain (action scope), not requirement-condition loss in generated artifacts. It does not test H1/H2 and shows no pre-final signal. Its missing repetition and clustering are the gaps our protocol (run_id/replication_id, project-level bootstrap) already closes. No claim or hypothesis changes. Keep the manipulation-validity review (A/B/C) as a gate: mechanical variant generation without a validity check is a threat we do not inherit. Possible later secondary factor (graded omission severity) is a human design decision. Product: wrong-target guessing suggests a different failure class than silent condition loss; do not merge them. | 5/10: preprint, public benchmark and explicit oracle design, but no statistics beyond rates, no oracle validation, domain transfer is indirect. |


## 2026-10-27 — Redundant interventions can distort test assessment

Search/read date: 2026-10-27; deduplicated by title and primary-paper URL.
Read the primary author-deposited PDF abstract, definitions, experimental method,
results, construct/internal/external threats and conclusion. No reproduction.

| Reference / status | Question, sample, method | Finding / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | --- |
| Papadakis, Henard, Harman, Jia and Le Traon, [Threats to the Validity of Mutation-Based Test Assessment](https://discovery.ucl.ac.uk/1508136/1/ISSTA16.pdf), ISSTA 2016; peer-reviewed proceedings, author-deposited manuscript | Five Unix utilities (Grep, Sed, Flex, Make, Gzip); mutation/test-suite simulation, compiler-equivalence filtering and observed test-kill subsumption; compares conventional and subsuming mutation scores. | Redundant mutants can inflate assessment and alter test-suite comparisons. Their Type-I-error estimate is conditional on a simulated experiment and its alternative mutation metric, not a universal false-positive probability. Surviving mutants were removed from the analysis; finite suites approximate subsumption; only five programs/tools, no requirements or LLM agents. | Thesis: methodological analogy, not H1/H2 evidence. Experiment: materialize the existing candidate queue and explicitly retain shared-source groups without inferring semantic subsumption. Product: many detected mutations do not by themselves establish broad obligation protection. Action: temporal protocol now contains a concrete 12-pair/6-project handoff, two content/identity commitments and the two shared-span groups; no admission or outcome-based filtering. | 8/10: reviewed primary empirical study, explicit algorithms and threats; synthetic comparisons, approximate subsumption and narrow code domain limit transfer. |

**Bounded incorporation.** The 12 existing candidates passed the current offline
source/deletion validator, but form only 10 distinct source-excerpt groups.
This observation is directly computed from the candidate metadata, not inferred
from the paper. Shared spans are not semantic equivalence or subsumption.
Project-level inference and the human admission gate remain unchanged; no
candidate, label, hypothesis, baseline or provider authorization changed.

## 2026-10-28 search note (no new entry)

Search date: 2026-10-28. One search on requirement omission in LLM code generation returned only sources already
entered (Orchid 2604.21505, ClarifyCodeBench 2607.00711, "When Prompts Go Wrong" 2507.20439, HumanEvalComm,
RealBench 2604.22659) plus ArchCode (Han et al., ACL 2024, doi:10.18653/v1/2024.acl-long.730). ArchCode was read
at abstract level only (requirement-conditioned code and per-requirement test generation, ranking by requirement
compliance; HumanEval-NFR). Method details, results and limitations were not read, so it is not scored and not
entered. Candidate follow-up: read the full paper before citing it as prior art for requirement-anchored tests
(a product/ablation question, not a change to H1/H2).


## 2026-10-28 — Correlation does not establish semantic-review adequacy

Search/read: 2026-10-28; DOI/title deduplicated. Read publisher abstract,
method, human-validation design/results and threats (Sections 3–5). No replication.

| Reference / status | Question, sample, method | Result / limits | Thesis, experiment, product / action | Credibility |
| --- | --- | --- | --- | --- |
| Paiva, Canedo and Rocha Filho, [From issue titles to requirements](https://doi.org/10.1007/s00766-026-00462-z), Requirements Engineering 31:7, published 26 May 2026; peer-reviewed | 150 OSS titles, five repositories; two generators, three prompts, 900 statements; LLM quality ratings and five humans reviewing 50 stratified items after separate calibration. | Prompt trade-offs; human alpha 0.150–0.394 despite significant human-mean correlations. Intrinsic textual quality excludes contextual completeness/correctness; score-stratified validation, few models/projects and stochastic reproducibility limit transfer. | Thesis: no H1/H2 evidence. Experiment: preserve independent judgments, separate calibration and adjudication; correlation cannot certify semantic admission. Product: drafting-quality scores do not establish obligation coverage. Action: publish two unfilled review slots for the existing 12 candidates; no synthetic human decisions. | 7/10: reviewed, explicit rubric and public replication materials; limited human sample and low agreement constrain proxy-validity claims. |

**Implementation boundary.** The new template reduces manual assembly only.
Coverage, schema, ordered-ID digest, null judgments and rejection by the existing
admission API were checked offline. These checks do not establish semantic
validity, source rights, independent people, external custody or a corpus freeze.


## 2026-10-29 — ArchCode is prior art for requirement-conditioned tests

Search/read date: 2026-10-29. Upgraded the 2026-10-28 abstract-only search hit,
deduplicated by DOI. Read primary ACL PDF abstract, framework (Section 3),
evaluation/results (Section 4), limitations and benchmark construction
(Appendix B). Other appendices were not comprehensively read; no replication.

| Reference / status | Question, sample, method | Finding / limitations | Thesis, experiment, product / action | Credibility |
| --- | --- | --- | --- | --- |
| Han et al., [ArchCode](https://doi.org/10.18653/v1/2024.acl-long.730), ACL 2024 long paper; peer-reviewed | Requirement inference conditions code and per-requirement tests; execution ranks candidates. HumanEval (164 tasks), CodeContests (165 test tasks), HumanEval-NFR; GPT-3.5-Turbo and WizardCoder. | Reports functional and NFR gains, with maintainability trade-offs. Small code tasks, inferred obligations and cascading-error risk; benchmark tests partly generated, then filtered/reviewed; some baselines imported rather than reproduced. | Thesis: no controlled omission intervention or T1–T3 H2 test. Experiment: separate inferred requirements from authorized reference obligations. Product: requirement-conditioned test generation is prior art; auditing an existing verifier against independently validated violations is the proposed distinction, not an established uniqueness claim. Action: retain independent admission and protect the real unfilled review template in CI. | 8/10: reviewed primary paper and released implementation; narrow tasks, author-curated benchmark and generation-dependent evidence constrain transfer. |

**Concrete incorporation.** Two persistent regressions bind the review template
to the current candidate-content digest and complete candidate coverage, and
ensure null human judgments cannot pass the admission API. These checks protect
the handoff only; they do not qualify semantic judgments or confirm H1/H2.
Do not claim novelty for requirement-to-test generation itself.


## 2026-10-30 — Report annotation tasks, not just completed forms

Search/read: 2026-10-30; deduplicated by DOI/title. Read primary ACL abstract,
Sections 3–7 and limitations; appendices not comprehensively read; no replication.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Kunilovskaya et al., [Who Annotates in NLP?](https://doi.org/10.18653/v1/2026.emnlp-main.396), EMNLP 2026 main; peer-reviewed | Task-level annotation-reporting audit: human gold 41 papers/72 tasks; LLM extraction 1,603 papers/2,667 tasks, validated on gold. | Reporting of training, adjudication and agreement is uneven. Keyword sampling, small gold set, extraction errors and topic mismatch limit population inference; missing reporting does not prove missing practice. | Thesis: methodological context, no H1/H2 evidence. Experiment: document staffing, rubric, calibration and pre-adjudication judgments separately from routing forms; implement isolated blank assignments with material commitments. Product: an auditable handoff is not validated semantic approval. Action: offline exporter, isolation/drift/overwrite regressions, protocol reporting requirements. | 8/10: reviewed, released data/code and explicit validation; moderate extraction reliability and sampling bias limit transfer. |

**Boundary.** The exporter reduces manual distribution errors, not annotation
uncertainty. It cannot verify independent people, rights, external custody,
source interpretation or rubric adequacy. No threshold or scientific label changes.


## 2026-10-31 — Separate detection, false alarms and trace-link recommendations

Search/read date: 2026-10-31. New source deduplicated by DOI/title. Publisher
abstract/status checked; full method, evaluation and threats read in author
postprint arXiv:2502.04916v8 (12 March 2026). No reproduction or byte-for-byte
comparison with the paywalled published version.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Etezadi et al., [Classifier or prompt: A case study on legal requirements traceability](https://doi.org/10.1007/s10664-026-10827-1), EMSE 31:85, 2026; peer-reviewed journal; [author postprint](https://arxiv.org/html/2502.04916v8) read | Sentence-transformer classifier and GPT-4o RICE prompts recover requirement–provision links. HIPAA: 1,891 requirements; new GDPR: 310 requirements across four documents/26 provisions; five few-shot examples withheld per document; five seeds/two temperatures. | RICE reports about 84% link recall but about 29% precision on GDPR; classifier transfer is weak. One prompted model, limited domains, expert-authored labels, few-shot dependence and proxy review cost limit external validity. | Thesis: link recovery is neither executable conformance nor temporal H2 detection. Experiment: keep numerator, denominator and positive-class semantics explicit; no new baseline adopted. Product: high recall does not establish reliable automatic compliance or low false-alarm burden. Action: retain as bounded context and separate temporal true/false/unlabeled warning accounting. | 8/10: reviewed, public artifacts, repeated prompt settings and unseen-document evaluation; narrow domain/model and proxy cost limit transfer. |

**Revisited source, no duplicate entry.** Jin and Chen (original row above;
7/10 unchanged): reread publisher abstract, paired design, confusion-matrix
definition, error trade-offs and threats, especially benchmark-test incompleteness.
Their positive class is correct code; our diagnostic positive class is terminal
defect. This explicit polarity mapping motivates the six temporal-accounting
regressions and protocol clarification. No label, threshold, H1/H2 or corpus change.


## 2026-11-01 — Process diagnosis is not deployable early warning

Search/read: 2026-11-01; deduplicated by title/arXiv ID. COLM acceptance verified
against the official accepted-paper list. Read author PDF v2 abstract, semantic
MDP method, aggregate metrics/results, limitations (Appendix A) and evaluation
protocol (C.1–C.4). Other appendices and all bifurcation algorithms were not
comprehensively read. No reproduction; use the PDF rather than inconsistent
earlier project-page summaries for numerical claims.

| Reference / status | Question, sample, method | Finding / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Chung, Byun, Vineet and Kim, [Where Did It Go Wrong? (WebStep)](https://arxiv.org/pdf/2606.15673), COLM 2026; peer-reviewed conference, author PDF v2 read | Six agents, 1,800 task instances, ten controlled websites; GUI actions mapped into deterministic semantic MDPs; exploration/execution, coverage and post-hoc trajectory diagnosis. | Similar terminal scores hide different process failures. Synthetic worlds/templates, restricted action space, privileged task-oracle states and differing agent inputs limit transfer. Safe-pass scoring can count a missing final commit as success. | Thesis: adjacent process-evaluation evidence, not controlled requirement omission or prospective H2. Experiment: keep oracle-derived diagnostics outside features; retain absent planned episodes separately from partial traces. Product: diagnosis is not proof of obligation preservation. Action: record scope/safe-pass threats and implement execution-plan reconciliation justified by an explicit missing-row counterexample. | 7/10: reviewed, explicit environment/metrics and limitations; constructed worlds, oracle dependence and code/data still marked coming soon on the project page constrain replication/transfer. |

**Implementation boundary.** Ordered planned IDs are a caller-supplied
commitment, not independent custody. Missing whole episodes stay unlabelled;
existing supplied-label bounds and complete-case rates do not become population
estimates. No H1/H2 definition, split, threshold or scientific label changes.


## 2026-11-02 — Review source evidence without treating reference code as truth

Search/read: 2026-11-02; deduplicated by title/arXiv ID. COLM acceptance checked
on the official list. Read author PDF v2 abstract, method, experimental setup,
results and discussion/limitations (Sections 3–6); detailed appendices not
comprehensively read. No replication.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Tu et al., [Who Guards the Benchmarks? (BenchGuard)](https://arxiv.org/pdf/2604.24955), COLM 2026; peer-reviewed conference; author PDF v2 read | Cross-artifact LLM/static auditing of instructions, references, evaluators and environments; ScienceAgentBench 102 tasks/12 confirmed discoveries, BIXBench Verified-50/24 expert-revision issues, five auditors. | Finds benchmark inconsistencies; discovery-set coverage differs from independent recall, and finding alignment is not precision. Uncalibrated confidence, incomplete expert issue sets, limited scientific domains and single-run backends constrain transfer. | Thesis: benchmark-validity context, no H1/H2 evidence. Experiment: oracle obligations need authoritative source support; keep outcome-informed audits outside blinded admission. Product: automated benchmark auditing is existing work, not exclusive novelty. Action: attach allowlisted source excerpts/remainders to isolated review forms and state the source-support rule in protocol/paper. | 8/10: reviewed, public implementation, author confirmation and independent revision set; incomplete ground truth and model-dependent auditing limit generalization. |

**Boundary.** Material projection is deterministic assembly, not semantic
validation, source-file re-verification, rights approval or independent human
review. No model is called and no empirical result or admission is produced.

## 2026-11-03 — Dataset lineage is not evidence of non-exposure

Search/read: 2026-11-03; deduplicated by DOI/title. Read publisher abstract,
methods, dataset, results, lineage discussion and threats (Sections 3–8).
No replication; the linked package was not independently audited.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Cleland-Huang and Vierhauser, [Automated classification of non-functional requirements twenty years later: why this isn’t a solved problem](https://doi.org/10.1007/s00766-026-00479-4), Requirements Engineering, 2026-10-25; peer-reviewed | 55-paper retrospective; PROMISE replication with LOPO/training-only thresholds; exploratory 614-conversation DevGPT analysis. | Agentic classifiers improve under a shared protocol. Contamination, reconstructed implementations and unvalidated conversational labels limit transfer. | Thesis: adjacent, not H1/H2 evidence. Experiment: lineage and exposure differ. Product: research agenda, not demand validation. Action: pre-export source checks with human gates retained. | 8/10: reviewed, explicit methods/limits, linked artifacts; narrow benchmark and reconstruction; package not audited here. |

**Implementation boundary.** `--source-root` verifies the existing proposed
source snapshot before isolated review export, including declared NOTICE hashes.
The operational counterexample is an exporter that can otherwise attach stale
local files without detecting drift. The paper supplies context, not an effect
estimate or a guarantee that hashing removes contamination. No scientific label,
corpus freeze, threshold or human approval changes.


## 2026-11-04 — Agreement diagnostics do not establish label validity

Search/read: 2026-11-04; deduplicated by DOI/title. Read publisher abstract,
scope, collaborative development method (Section 3), metrics and human
validation guidance (5.5/5.7), limitations/mitigations and conclusion.
No empirical replication or evaluation of guideline effectiveness was conducted.

| Reference / status | Question, data, method | Finding / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Baltes et al., [Guidelines for empirical studies in software engineering involving large language models](https://doi.org/10.1007/s10664-026-10922-3), EMSE 32:64 (2027), online 2026-11-03; peer-reviewed journal | 22 researchers collaboratively developed seven study types/eight guidelines, with internal/external review and illustrative examples. | Reporting guidance, not measured effectiveness; examples are not a systematic review. Agreement cannot establish validity. | Thesis: methodological context, not H1/H2 evidence. Experiment: retain independent judgments and expose disagreement; thresholds/open-model choice need human decisions. Product: supports auditability, not demand. Action: offline pre-adjudication report. | 8/10: reviewed, transparent process/checklist; expert guidance without causal validation of effectiveness. |

**Decision boundary.** The optional reporter provides raw per-field agreement
and descriptive nominal decision kappa for one fixed reviewer pair, retaining
marginals and undefined cases. This is an implementation aid, not a decision
to adopt kappa as the primary reliability criterion. No cited alpha threshold,
single-rater shortcut, LLM replacement or open-provider configuration is adopted.
Human approval of rubric, staffing, metric/adequacy rules and rights remains
pending. A proposed open-model baseline or documented exclusion remains a
design question; this source does not silently override the current protocol.

## 2026-11-05 — Elicitation coverage and agreement are different measurements

Search/read: 2026-11-05; deduplicated by DOI/title. Read publisher abstract,
pipeline/design, data and matching method, quantitative results, human-agreement
analysis and limitations (Sections 3–9). No replication; linked package not audited.

| Reference / status | Question, sample, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Curto, Semini and Marques-Neto, [Evaluating multi-LLM pipelines for early-stage software requirements elicitation](https://doi.org/10.1007/s10664-026-10981-6), EMSE 32:63 (2027), online 2026-11-03; peer-reviewed journal | Generate–Unify–Improve across four SRS cases; human study rates 145 requirements with two professionals/nine student groups. | Coverage/precision trade-off; prevalence affects agreement. Thresholded embedding alignment lacks expert pairwise validation; narrow academic scope, proprietary models and contamination risk limit transfer. | Thesis: elicitation context, not omission/H2 evidence. Experiment: retain marginals; no binary recoding, AC1 or cutoff adopted. Product: candidate elicitation requires curation, not verified conformance. Action: synthetic high-agreement/negative-kappa regression. | 7/10: reviewed, explicit method and linked artifacts; unvalidated matching and limited human sample; package not audited. |

**Independent implementation rationale.** Review-content binding addresses the
explicit counterexample of changed reasons with unchanged aggregate statistics;
the elicitation paper does not establish that hashing authenticates annotations.
Its prevalence discussion motivates a bounded regression, not a new reliability
criterion or import of published observations. Existing human adjudication and
rubric/metric approvals remain pending.


## 2026-11-06 — Artifact checks and unambiguous review inputs

Search/read: 2026-11-06. Read the ESEM proceedings abstract, evaluation design,
results and validity limitations, and RFC 8259 Section 4. Deduplicated by DOI or
standard number. The ESEM prototype was not replicated.

| Reference / status | Question, sample, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Amougou Mbida and Angermeir, [An Agentic Approach Towards Replication Package Quality Evaluation](https://doi.org/10.4230/LIPIcs.ESEM.2026.58), ESEM 2026 Emerging Results, Vision & Reflection proceedings, 2026-10-05 | Can agents assess artifact readiness? 31 operationalized criteria; five purposively selected packages, ten runs each; author comparison and seven-person pilot. | 91.4% inter-run consistency and 75.4% micro-agreement against an author reference; small familiar sample and no reference inter-rater estimate. | Thesis: adjacent reproducibility evidence only. Experiment: keep mechanical checks separate from validity and independent reproduction. Product: a related artifact-review workflow, no demand validation. Action: retain as context; do not add an LLM artifact judge. | 7/10: published proceedings, transparent setup and linked artifacts; exploratory sample and fallible reference limit transfer. |
| Bray, [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259#section-4), IETF Standards Track, 2017 | JSON interchange interoperability; normative specification, no empirical sample. | Duplicate object names can yield different decoder behavior, including retaining only the final value. | Thesis: no H1/H2 relevance as evidence. Experiment: reject duplicate members before binding review content. Product: unambiguous import is a useful interface contract. Action: strict CLI intake plus literal and escaped-key regressions. | 10/10 for JSON interoperability guidance; primary standard, not an empirical validity study. |


## 2026-11-07 — Provider qualification and repeated-run uncertainty

Search/read: 2026-11-07; deduplicated by arXiv ID/title. Read author v2 abstract,
setup, metrics, results and recommendations; append-only context restriction
noted. No separate limitations section was found; scope limits below include
our assessment. Workshop search metadata was found, but its PDF was inaccessible;
conservatively retain the author preprint status here.

| Reference / status | Question, sample, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Bjarnason, Silva and Monperrus, [On Randomness in Agentic Evals](https://arxiv.org/html/2602.07150v2), 2026, author preprint v2 (2026-03-23) | SWE-Bench-Verified, three models/two scaffolds, ten repeated evaluations across temperature settings; 60,000 trajectories. | Single-run scores vary by 2.2–6.0 percentage points; variability remains at temperature zero. Benchmark/model scope and append-only contexts limit transfer. | Thesis: randomness context, not H1/H2. Experiment: retain repetitions/configuration qualification; no imported power estimate or repetition count. Product: report variability before ranking configurations. Action: contextual entry only; do not force a baseline change. | 7/10: detailed setup, metrics and linked artifacts; author preprint read, not reproduced, bounded benchmark scope. |

**Independent blocker reduction.** Provider declarations now require matching
local qualification-report bytes before they count in readiness. The new tests
use a visibly synthetic receipt, not provider-backed observations. Matching
bytes cannot authenticate a provider, prove native checkpoint timing or replace
human approval. The current candidate remains no-go. CI remains an external
blocker pending an executable runner/check result.


## 2026-11-08 — Explainable provenance is broader than retained evidence

Search/read: 2026-11-08; deduplicated by title/arXiv ID. Read the author PDF
abstract, stakeholder rationale, proposed methods and open challenges. Official
ICSME program confirms the Visions and Emerging Results track. No replication
or re-analysis of the earlier empirical studies cited by the authors.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Velasco et al., [On Automated and Explainable Provenance of AI-Generated Code](https://ojcchar.github.io/files/48-icsme26-ai-provenance.pdf), ICSME 2026 Visions and Emerging Results; author manuscript read | Research vision across prompt-, instance-, factor- and model-component-to-output traceability; motivates future empirical work using earlier stakeholder studies. | Proposes post-hoc causal/interpretability techniques; no completed validation of the full program. Model access, unavailable training data and faithful attribution remain challenges. | Thesis: adjacent provenance positioning, not T1–T3 early-warning or H1/H2 evidence. Experiment: retained artifacts alone do not establish causal explanation. Product: existing research direction, no exclusive novelty or demonstrated demand. Action: context only; do not import causal claims. | 7/10: recognized venue/track and explicit proposed agenda; vision rather than validated end-to-end method. |

**Independent implementation rationale.** Exclusive creation of readiness
reports addresses a reproducible overwrite counterexample, not a result claimed
by this vision paper. Preserving evidence is necessary for audit, but does not
establish authentic custody, causal provenance or scientific validity.

## 2026-11-09 — Asymmetric exposure and versioned evidence

Search/read: 2026-11-09. Screened RE/LLM requirements, agent trajectory
observability and evaluation validity; deduplicated against this matrix by title,
DOI and arXiv identifier. Read the author manuscripts' abstracts, methods,
results and validity sections; checked venue status separately.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Al-Kaswan et al., [Model See, Model Do?](https://doi.org/10.1145/3793302.3793341), MSR 2026 Technical Papers, peer-reviewed; [author manuscript](https://arxiv.org/abs/2601.10496), [replication package](https://doi.org/10.5281/zenodo.17423424) | Does asymmetric training exposure alter bug/fix preference? 16,899 ManySStuBs4J Java pairs; Stack-v2 Data Portraits, exposure strata, token likelihood and sampled completions on open-weight code models. | Bug-only exposure coincided with more verbatim bug reproduction; some likelihood measures changed preference across exposure strata. Bloom-filter membership is approximate, file prefixes may admit several valid completions, and results are limited to selected code models and Java single-statement repairs. | Thesis: asymmetric exposure can confound a paired contrast. Experiment: preserve which exact candidate was audited and review both variants; registry no-hit remains unknown exposure. Product: expose audit scope and unknowns in triage. Action: bind candidate content to the registry report; do not import code-completion effect sizes or treat this as H1/H2 evidence. | 8/10: peer-reviewed, explicit measures and public code/data package; indirect task and proxy exposure. |
| Djiré et al., [Quantifying Memorization Advantage in Code LLMs](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/37/Quantifying-Memorization-Advantage-in-Code-LLMs), ICSE 2026 Research Track, peer-reviewed; [author manuscript](https://arxiv.org/abs/2604.13997) | Can perturbation sensitivity proxy memorization advantage? Eight open code LLMs, 19 benchmarks across generation, understanding, vulnerability detection and bug identification; compares original and perturbed inputs. | Sensitivity varied by model and task; CVEFixes and Defects4J showed low measured advantage. Perturbations may change difficulty, and low sensitivity does not establish lack of training exposure. Results depend on the tested versions and benchmarks. | Thesis: separate novelty from performance on rewritten inputs. Experiment: review whether rewrites preserve obligations and report sensitivity only as a diagnostic. Product: do not use low sensitivity as a provenance badge. Action: retain as methodological context; no new confirmatory arm. | 8/10: peer-reviewed and broad documented evaluation, with a reproducible perturbation concept; proxy and domain limits constrain transfer. |
| Khan and Kumar, [Soei: Structured Observability of Evidence and Intent for Multi-Agent AI Software Engineering](https://doi.org/10.48550/arXiv.2610.39468), 2026 arXiv preprint, no peer-reviewed venue verified | Can passive logs distinguish completion claims from observed checks? 45 Copilot sessions from one developer, 2,336 prompt-delimited episodes, 893 code-editing episodes; rules with blind sampled audits, path-based lineage and local ledger prototype. | The adjusted estimate of episodes without a visible post-edit check was 23.4%. External checks were invisible, the author audited their own corpus, raw data were not published, and path reuse can mistake a replaced file for the original. Digest lineage is future work. | Thesis: verification activity differs from semantic retention. Experiment: keep trace status out of the T4 label and retain content identity. Product: explore local, content-minimizing triage with explicit unknown states. Action: compare this architecture as adjacent work; do not use its rates as H2 evidence. | 6/10: transparent classifier and sensitivity analysis, but a preprint, one private corpus and limited independent replication. |

The implementation change addresses a concrete counterexample in the readiness
gate: an older registry report could satisfy coverage after a valid edit to the
same intent. Content binding improves audit reproducibility; it neither tests
provider training membership nor changes the experimental design.

## 2026-11-10 — Matched context and what a detector gain establishes

Search/read: 2026-11-10. Screened recent requirements-defect, benchmark
contamination, agent replay, and provenance work against existing titles and
DOIs. Read the published abstract, design, results, validity and artifact statement.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Chen et al., [Do LLM Vulnerability-Detection Agents Reason Better? An Empirical Decomposition of Robustness, Resistance, and Grounding](https://doi.org/10.4230/LIPIcs.ESEM.2026.28), peer-reviewed ESEM 2026 Technical Track; [replication package](https://github.com/cielverse/llm-vuln-agent-reasoning-eval) | Which gains are recoverable by replaying selected tool context, and which remain after matching it? Six base models and six conditions on paired JITVUL, with SecVulEval and SV-TrustEval-C as auxiliary datasets; perturbation, misleading-cue and grounding probes. | In the largest improvement case, matched-context replay recovered much of the gain; the remaining gain was associated mainly with more positive predictions. Aggregate performance did not consistently improve robustness, resistance or grounding. Replay is conditional on agent-selected traces; synthetic cues, subset denominators and a single-author qualitative audit limit interpretation. | Thesis: incremental prediction does not establish a semantic or causal explanation. Experiment: maintain a common evaluation population and report alert rates and eligible denominators alongside discrimination. A trace-selected replay can inform a separate diagnostic but cannot substitute for pre-T4 evidence. Product: distinguish alert volume from actionable, constraint-grounded alerts. Action: document this interpretation boundary; no change to the B3–B0 estimand. | 8/10: peer-reviewed, transparent comparisons and public artifacts; external-service reruns and a different task limit replication and transfer. |

## 2026-11-11 — Acceptance specification syntax, coverage and agreement

Search/read: 2026-11-11. Screened requirements defects and generation, annotation,
agent workflow evidence and observability for overlaps. Read the published
abstract, methods, results and limitations of the new source below.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Deininger and Slany, [Valid but Not Always Runnable: An Open, Reproducible Benchmark of Large Language Models Drafting Gherkin Scenarios](https://doi.org/10.3390/ai7090359), AI 7(9), 2026, peer-reviewed journal article | Can LLMs turn requirements into usable Gherkin? Eight models, 74 artifacts from three corpora and five repetitions, yielding 2,960 primary generations. Parser and Cucumber loading checks, judged coverage, a gold-reference comparison and 72 blinded generations rated by two students. | 78% loaded in Cucumber despite high syntactic validity. The judge approximated human score magnitudes but ranked individual coverage less reliably. No step bindings or application execution; the two raters authored the gold standard, the calibration sample is small, and corpus and format effects are confounded. | Thesis: syntax and runner loading are distinct from retention of a testable condition. Experiment: keep constraint-level blinded labels separate from automated syntax and runner checks; do not import judge scores or thresholds. Product: show semantic evidence separately from parse/load status. Action: retain as adjacent evidence for rubric discussion; no change to H1/H2 or label policy. | 8/10: peer-reviewed, detailed methods and open materials; limited calibration and no executable outcome validation. |

## 2026-11-12 — Repository plans and independent interpretation

Search/read: 2026-11-12. Screened requirements defects and annotation, agent
workflow evidence and provenance. Deduplicated the published title, DOI and
author-manuscript identifier. Read the abstract, methods, results and validity
sections of the proceedings paper.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Abubakar et al., [An Exploratory Study of Agent Plans for Agentic AI Coding Tools in Open-Source Software](https://doi.org/10.4230/LIPIcs.ESEM.2026.54), peer-reviewed ESEM 2026 Emerging Results, Vision & Reflection; [supplement](https://zenodo.org/records/20513532) | How are agent plans preserved and what guidance do they provide? Screened 36,710 GitHub repositories and found 85 eligible Markdown plans in 10 repositories. Repository metadata, qualitative activity coding, and heading analysis; two researchers independently coded the plan activities before reconciliation. | Plans often specified implementation steps, concrete locations and validation. Pre-reconciliation SWEBOK coding had 80% raw agreement (kappa about 0.76). The directory filter misses transient and differently stored plans; few projects, manual interpretation, and uncertain authorship limit generalization. No execution outcomes were measured. | Thesis: a saved plan can record intended work but does not establish execution or retention at T4. Experiment: keep pre-adjudication judgments and resolution separate; no kappa threshold or plan-only feature is adopted from this study. Product: link a plan to runtime evidence before presenting a verification claim. Action: retain as adjacent context; enforce the existing separation of recorded approvals and human adjudication in readiness. | 7/10: peer-reviewed exploratory track, transparent coding and supplement, but narrow corpus and no outcome validation. |

## 2026-11-13 — Public traces as partial evidence of coding-agent adoption

Search/read: 2026-11-13. Screened requirements generation and uncertainty,
software-agent evaluation and provenance. Deduplicated by title and DOI.
Read abstract, sampling and detection methods, results and limitations.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Robbes et al., [Agentic Much? Adoption of Coding Agents on GitHub](https://doi.org/10.1145/3822180), TOSEM 2026, peer-reviewed; [author manuscript](https://arxiv.org/abs/2601.18341), [replication material](https://zenodo.org/records/19256968) | How visible is coding-agent adoption in open-source development? 128,018 selected GitHub projects; repository and contribution traces, including co-authorship signals, with different attribution heuristics and a manual analysis of sampled commits. | The February 2026 estimate ranged from 22.20% to 28.66% under the study definitions. Public activity and maturity filters restrict transfer; missing or misleading markers and unmerged work can bias detection. End artifacts cannot identify the extent or timing of human versus agent involvement. | Thesis: public attribution does not establish constraint retention or early detection. Experiment: distinguish missing recorded evidence from negative outcomes and preserve the T1–T3 cutoff. Product: use CI and PR workflows as a discovery channel, with unknown attribution explicit. Action: retain as context; do not use these rates for market sizing or as support for H1/H2. | 8/10: peer-reviewed, large documented sample and replication material, but indirect attribution and a selected public population. |

## 2026-11-14 — Granularity and the limits of structural agreement

Search/read: 2026-11-14. Screened software requirements and agent evaluation,
then deduplicated by title and DOI. Read abstract, design, results and validity
sections of the published paper below.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Coppola et al., [On Coding Agent Issue Localization Accuracy](https://doi.org/10.4230/LIPIcs.ESEM.2026.59), ESEM 2026 Emerging Results, Vision & Reflection, peer-reviewed | Do agent patches touch the same packages, classes and methods as human fixes? 2,441 issue-fixing commits from ten Java projects; three open-weight models using OpenCode, one run per configuration and issue; compare modified entities against historical fixes. | Agreement was better at package than class or method level. Structural overlap misses equivalent fixes, the study used one harness and one run per condition, issue-text quality was not controlled, and historic fixes may have been seen in training. | Thesis: coarse agreement does not establish condition retention. Experiment: keep constraint-level semantic judgments and stochastic repetitions; do not substitute structural overlap for labels. Product: treat location as navigation evidence rather than proof of correctness. Action: retain as context without changing H1/H2. | 7/10: peer-reviewed exploratory study with explicit design and sizable within-domain sample; single stack and reference-equivalence limitations constrain transfer and replication. |

## 2026-11-15 — Observable workflow changes and review quality

Search/read: 2026-11-15. Screened requirements and agent evaluation work; deduplicated by title and DOI. Read the abstract, design, results and discussion.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Hamza, Siemon and Awan, [Does Working with AI Agents Change How Developers Code, Test, and Review?](https://doi.org/10.4230/LIPIcs.ESEM.2026.67), ESEM 2026 Emerging Results, Vision & Reflection; peer-reviewed | Is visible agent adoption associated with changes in developer practices? AIDev longitudinal study of 669 developers in 103 adoption repositories, with 228 comparison developers; within-subject comparisons and difference-in-differences. | PR descriptions became longer and testing measures improved modestly. Review changes did not survive the adjusted comparative analysis. First observable agent PR may postdate use; concurrent workflow changes and proxy metrics limit interpretation. | Thesis: workflow activity is not constraint retention. Experiment: preserve task identity and report semantic outcomes separately from activity proxies. Product: measure the correctness and actionability of alerts apart from review speed or volume. Action: retain as adjacent evidence; no new causal claim or change to H1/H2. | 7/10: peer-reviewed and accompanied by replication materials, with explicit comparisons but observational exposure and indirect outcomes. |

## 2026-11-16 — Generated tests and executable-oracle stability

Search/read: 2026-11-16. Deduplicated by DOI and title; read the author version's
abstract, methodology, results, and validity discussion.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Berndt et al., [On the Flakiness of LLM-Generated Tests for Industrial and Open-Source Database Management Systems](https://doi.org/10.1145/3786583.3786919), ICSE-SEIP 2026, peer-reviewed; [author version](https://arxiv.org/abs/2601.08998) | How often are amplified tests flaky, why, and can prompt context transfer flakiness? Two models and four DBMSs (SAP HANA, MySQL, SQLite, DuckDB); reruns, manual cause coding, and a targeted transfer experiment. | Unspecified collection order explained 72 of 115 identified flaky tests. Models also inherited flaky behavior from test context. The workloads, engines, models and rerun coverage bound the result; industrial data access limits replication. | Thesis: an unstable test outcome is not evidence of lost requirements. Experiment: if executable verification is approved, qualify oracle stability separately from stochastic generation and keep unstable checks out of definitive labels. Product: surface oracle instability separately from semantic loss. Action: retain as adjacent evidence pending the outcome decision; no imported rate or design change. | 8/10: peer-reviewed, explicit multi-system method and targeted transfer check, with limited generalization and industrial replication. |

## 2026-11-17 — Public benchmarks and incomplete evidence of exposure

Search/read: 2026-11-17. Screened requirements, agent evaluation, and benchmark contamination; deduplicated by title. Read the authors' manuscript and verified the proceedings track.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Liang, Garg and Zilouchian Moghaddam, [The SWE-Bench Illusion](https://conf.researchr.org/details/icse-2026/icse-2026-software-engineering-in-practice/29/The-SWE-Bench-Illusion-When-State-of-the-Art-LLMs-Remember-Instead-of-Reason), ICSE-SEIP 2026; [author manuscript](https://openreview.net/pdf/98a6b9caae2f6f7ab494a1ade2870426768e71a1.pdf) | Can models recover repository-specific details without repository context? Compares issue-only file-path prediction and function reproduction across SWE-bench and comparison datasets. | The conference abstract reports up to 76% path accuracy on SWE-bench Verified vs up to 53% on repositories outside SWE-bench. Dataset differences and indirect memorization probes prevent inferring training membership or a causal contamination effect from that comparison. | Thesis: public-source familiarity remains a threat after registry screening. Experiment: retain paired exposure checks and report unknown training exposure. Product: expose the scope of the evidence instead of claiming novelty. Action: record as context; do not import the observed rates. | 7/10: peer-reviewed practice track and inspectable probes, but indirect membership evidence and non-equivalent comparison datasets. |

## 2026-11-18 — Leaderboard evidence and reproducibility

Search/read: 2026-11-18. Screened benchmark and contamination literature; deduplicated by title and DOI. Read the study's abstract, methodology and results.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Martinez and Franch, [What's in a Benchmark? The Case of SWE-Bench in Automated Program Repair](https://doi.org/10.1145/3786583.3786904), ICSE-SEIP 2026, peer-reviewed; [author version](https://arxiv.org/abs/2602.04449) | Who submits to SWE-Bench, which models and products are used, and how open are submissions? Descriptive analysis of 79 Lite and 133 Verified entries, classifying submitters and approaches and comparing recorded resolution scores. | Industry submissions and proprietary models were prominent, while open academic approaches remained competitive. Self-selected submissions, evolving leaderboards and bundled model/harness choices limit causal attribution and generalization. | Thesis: leaderboard scores do not measure retention of testable conditions. Experiment: preserve configurations and denominators when comparing providers. Product: disclose whether results are reproducible beyond the displayed score. Action: retain as context for reporting; no imported effect estimate or H1/H2 change. | 8/10: peer-reviewed, traceable public inputs and explicit analysis, with observational selection and incomplete visibility into proprietary approaches. |

## 2026-11-19 — Versioned dependencies and oracle scope

Search/read: 2026-11-19. Deduplicated by title and DOI. Read abstract, experimental design, results, and threats of the new proceedings source below.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Nam and Yang, [Hidden Dependencies in LLM-Enabled Code Generation: An Empirical Study of Regressions and Escaped Failures](https://doi.org/10.4230/LIPIcs.ESEM.2026.51), ESEM 2026, peer-reviewed; [replication package](https://zenodo.org/records/21988303) | How do model, prompt and retrieval changes affect regressions and oracle escapes? 120 CodeRAG-Bench HumanEval tasks, three seeds and eight conditions (2,880 generations), layered oracles, plus answer-stripped and self-excluded retrieval controls. | Canonical answer-bearing retrieval explained much of the apparent regression signal; oracle visibility changed measured escape rates. Evaluator corrections were audited. Small function tasks, model capability confounds, runtime differences in extended runs and restricted seeds limit deployment interpretation. | Thesis: provenance needs exact dependency versions and a stated oracle scope. Experiment: preserve plan and configuration identity; qualify labels separately from readiness checks. Product: retain input-to-report linkage for CI diagnostics. Action: add the CLI plan-byte digest; no new effect estimate or H1/H2 change. | 8/10: peer-reviewed, transparent corrections and archived evidence; task, retrieval and runtime limits restrict generalization. |

## 2026-11-20 — Inspect benchmark quality evidence and declared audit scope

Search/read: 2026-11-20. Screened requirements defects and LLM-assisted RE, agent process evaluation, benchmark methods, and GenAI telemetry/privacy. Deduplicated by title and arXiv identifier. Read the proceedings abstract and downloaded publisher-linked PDF: study design, statistics, human study, alternative views and labeling criteria. Earlier versions used a different title and 274 benchmarks; retain the published source below rather than adding a second entry.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Cao et al., [Position: Code Benchmarks Should Prioritize Rigor, Reliability, and Reproducibility](https://proceedings.mlr.press/v306/cao26ag.html), ICML 2026, PMLR 306:169590–169655; peer-reviewed position paper with empirical profiling; [publisher-linked PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/cao26ag/cao26ag.pdf); arXiv:2501.10711 | How should code benchmarks document quality? Profiles 672 benchmarks from 2014–2025, examines 30 selected cases and surveys 49 researchers; independent literature labels with consensus resolution. | HOW2BENCH supplies 55 prioritized criteria. Reported quality practices lag benchmark growth. Labels depend on explicit reporting, so undocumented practice can be classified as absent; selected cases and self-reported opinions do not establish checklist effectiveness. Some narrative denominators differ internally. | Thesis: benchmark quality is separate from semantic-condition retention. Experiment: require inspectable scope and byte identity for exposure evidence. Product: display audit scope rather than promise contamination freedom. Action: add inventory count/unique-path/hash validation and six regressions; no imported rates or H1/H2 change. This is our implementation bridge, not an experimentally validated prescription from the paper. | 8/10: recognized peer-reviewed venue, inspectable method and annotation criteria; normative contribution, documentation dependence and denominator inconsistencies limit quantitative interpretation. |

## 2026-11-21 — Context-dependent requirement judgments

Search/read: 2026-11-21. Screened requirements quality and LLM-assisted RE, agent process evaluation, provenance/GenAI telemetry, empirical evaluation and product triage. Deduplicated the source below by DOI/title against this matrix. Read the publisher's abstract, dataset construction, context pipeline, evaluation, results and limitations. Sources already recorded (including ESEM 2026.82 and code-to-requirements synthesis) were not added again.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Poulsen, Guertler, Eisenbart, Tomidei and Sick, [Context-aware large language models for ambiguity detection in requirements](https://doi.org/10.1017/pds.2026.10607), Proceedings of the Design Society 6, DESIGN 2026, pp. 2493–2502; peer-reviewed proceedings | Does project context improve ambiguity detection? 246 JWST requirements plus 246 LLM-mutated variants; Llama-3.3-70B with/without a distilled context block; Llama-3.1-8B and temperature sensitivity checks. | Context improves precision with broadly similar overall recall. One aerospace source, assumed original/injected labels with only sampled manual checking, synthetic mutations and limited model families restrict transfer. Context is mined partly from original requirements; context and instructions change together, so this is not a pure context-only intervention. | Thesis: ambiguity judgment is separate from observed condition loss. Experiment: audit permitted context and keep privileged reference/label data out of prediction inputs; no H2 validation. Product: context-aware triage remains a hypothesis. Action: add the protocol's context-scope caution; retain the existing content-only comparator as pending, without changing primary definitions or declaring a freeze. The independent checkpoint-reporting improvement addresses temporal visibility, not an effect demonstrated here. | 7/10: recognized proceedings, inspectable method and sensitivity checks; single-project corpus, incomplete human label validation and bundled prompt changes limit causal and external validity. |

## 2026-11-22 — Compatibility, detection strength and explicit denominators

Search/read: 2026-11-22. Screened requirement defects and LLM-assisted acceptance testing, agent process evaluation, provenance/GenAI telemetry, grouped empirical methods and product triage. Deduplicated by DOI/title; TraceProbe and the requirement-conformance reviewer study were already recorded. Read the new source's abstract, methods, metrics, main/ablation results, discussion and limitations; supplementary-package reproducibility was not independently verified.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Shi and Song, [ReqTestAgent: execution-grounded language-model agents for acceptance testing under requirement ambiguity](https://doi.org/10.3389/frai.2026.1960601), Frontiers in Artificial Intelligence 9:1960601, 19 October 2026; peer-reviewed research article with named reviewers | Can interpretation, retrieval and execution feedback yield compatible, fault-detecting tests? 25 Orchid/BigCodeBench tasks × four ambiguity variants; 189 main-pool mutants; verifier-enhanced baselines and ablations; paired task-level inference. | Verification supplies the main canonical-validity gain. Compatibility, mutation strength, macro means and pooled rates are distinct. Small function tasks, available reference implementation, source annotations, reused mutants and a second endpoint on only ten tasks limit transfer. Held-out mutants come from the same generator. | Thesis: acceptance-test compatibility is not retained acceptance-criteria conditions or early-warning validity. Experiment: publish class composition and confusion counts without changing estimands; keep reference feedback outside the unmitigated feature plane. Product: interpretation records may support inspection, but saved effort is unproven. Action: add denominators/undefined-precision handling and protocol scope caution; import no rates, labels or H1/H2 claims. | 7/10: peer-reviewed, explicit controls, grouped analysis and declared replay materials; small selected sample, reference access and incomplete independent replication limit credibility outside this setting. |

## 2026-11-23 — Prompt defects, retained cues and static detection

Search/read: 2026-11-23. Screened requirement defects/LLM-assisted RE, agent process evaluation, provenance/telemetry, grouped methods and product alternatives. Deduplicated by title, DOI and SpecValidator name. Read the new proceedings abstract and PDF sections on mutation construction, human validation, study design, grouped split, results and limitations. A TSE trajectory-analysis survey surfaced but was not incorporated because its publisher full text was not read.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Akli, Papadakis, Cordy and Le Traon, [Natural Language Defects in Code Generation Prompts: Empirical Impact and Lightweight Detection](https://doi.org/10.18653/2026.findings-emnlp.1908), Findings of EMNLP 2026, pp. 40649–40663; peer-reviewed proceedings; [PDF](https://aclanthology.org/2026.findings-emnlp.1908.pdf) | How do prompt defects affect code correctness and can a static classifier detect them? Ten models, three Python benchmarks, 2,193 originals and 6,573 mutants; LLM validation plus a 100-mutant human sample; problem/duplicate-disjoint classifier split. | Effects differ by defect and benchmark; retained examples can preserve omitted information. Static defect classification is feasible. Synthetic mutations, sampled human checking, greedy decoding and benchmark scope limit interpretation and transfer. | Thesis: textual defect is not observed condition loss. Experiment: retain residual-cue review and null/recovered outcomes; do not reuse static defect labels as terminal labels. Product: static prompt checking is an alternative capability, not proof of semantic-loss diagnosis. Action: add the protocol boundary condition; any learned comparator remains a human design decision. No imported effect estimate or H1/H2 validation. | 8/10: recognized peer-reviewed proceedings, inspectable operators, grouped split and explicit validation limits; the replication package was not independently rerun, and stochastic/project-level generalization remains open. |

## 2026-11-24 — Trajectory attribution, observability and utility

Search/read: 2026-11-24. Screened requirements/LLM-assisted RE, agent process evaluation, observability, empirical controls and product triage. Deduplicated by DOI/title. Completed the survey deferred on 2026-11-23 using the authors' repository PDF; read abstract, definitions, search/quality assessment, synthesis, evaluation guidance and challenges. Publication metadata was checked against IEEE and the authors' institution. The review's evidence cutoff is April 2026, not its November issue date.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| J. Wang et al., [A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement](https://doi.org/10.1109/TSE.2026.3717765), IEEE TSE 52(11):3406–3426, 2026; peer-reviewed survey; [authors' PDF](https://raw.githubusercontent.com/IcyFeather233/Awesome-LLM-Agent-Trajectory-Analysis/main/LLMAgentTraceAnalysisSurvey.pdf) | How are agent trajectories classified, attributed, monitored and used for improvement? Four-database search plus venue search; 1,652 retrieved records, 55 retained; two reviewers with adjudication and quality screening. | Synthesizes taxonomies, attribution methods, enhancement, tools and benchmarks. Limited step localization and benchmark diversity remain; diagnostic accuracy need not imply repair utility. Title-based retrieval and quality thresholds can affect recall; 31 included works were preprints, and reported methods/metrics are heterogeneous. | Thesis: condition loss, inevitable failure and responsible-agent labels are different constructs. Experiment: retain prefix-only access and separate retrospective replay from H2 features. Product: evaluate usefulness/saved effort separately. Action: add the protocol distinction; do not import effect rates or benchmark labels. Reproducing exposure findings is an independent implementation control, not a survey result. | 8/10: recognized peer-reviewed journal, explicit search and reviewer process, accessible author text; mixed primary-evidence status, cutoff and heterogeneous evaluations limit inference. |


## 2026-11-25 — Rubric scope and ambiguous exposure records

Search/read: 2026-11-25. Screened requirement defects and LLM-assisted RE,
agent process evaluation, provenance/telemetry, stochastic evaluation and
privacy/product integration. Deduplicated by DOI/title against this matrix.
Read the publisher abstract, methods, rubric construction, format comparison
and limitations below. The SBSI mapping-study DOI 10.5753/sbsi.2026.248317 was
discovered but its full text was not retrieved; defer incorporation. Other
search hits remain screening leads, not evidence read or adopted.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Sabatucci et al., [A Methodology for the Systematic Evaluation of LLMs in Requirement Engineering Tasks with No Ground Truth](https://doi.org/10.3390/systems14060598), Systems 14(6):598, 2026; peer-reviewed journal | Can structured knowledge support evaluation? Six synthetic profiles, eight factors, 48 rubric entries; ten models compared across formats using an LLM judge. | Reports stronger commercial-model convergence, not correctness validation. Shared RAG/rubric knowledge risks circularity; synthetic domain and judge bias limit transfer. The text also conflicts on whether results are presented and dates Opus 4.5 to February 2025. | Thesis: convergence does not establish condition-loss validity. Experiment: retain blind labels/holdout. Product: rubric traceability is context only. Action: protocol boundary; no imported rates or substitution of labels. Parser fix independently motivated. | 6/10: peer-reviewed, accessible method; small surrogate task, reporting inconsistencies and no independent replication constrain trust. |

Independent implementation follow-through: reject duplicate raw registry members
before audit/replay can silently discard exposed text. Eight regressions failed
before the fix; 88 affected tests pass afterward, including two readiness
integration checks. Existing 898-file replay remains valid; 12 empirical gates
remain open. This strengthens evidence preparation without changing H1/H2,
the label plane, corpus commitments or the separate product line.


## 2026-11-26 — Project identity and assessor context

Search/read: 2026-11-26. Screened requirements defects and acceptance generation,
agent process evaluation, provenance/privacy tools, grouped empirical methods
and product alternatives. Deduplicated by DOI/title against this matrix. Read
the new paper's abstract, design/materials, analysis, results and limitations
from the full author-text PDF via an arXiv mirror. Publisher access to the SBSI
mapping study remained unavailable; process-attribution paper 2608.22960 also
could not be retrieved in full. Neither lead is treated as newly read evidence.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Unterbusch et al., [Adapt the Object to the Subject: Representative Study Material for Empirical Software Engineering](https://doi.org/10.48550/arXiv.2611.07772), 2026, arXiv v1; preprint, proceedings status unverified | Does context adaptation improve perceived representativeness/assessability? 31 practitioners, 20 ratings each; randomized, blinded 2×2 within-subject design; Bayesian ordinal analysis and sensitivity checks. | Adapted requirements received better perceived ratings; actual task correctness was unmeasured. Convenience recruitment, partial unblinding, one generator and participant/material confounding limit inference. | Thesis: confidence is not condition preservation. Experiment: document annotator context fit; retain blind labels. Product: perceived usefulness needs behavioral validation. Action: protocol validity note; no synthetic-corpus replacement or imported effects. | 7/10: transparent controlled design and explicit threats; preprint status, proxy outcomes and unreplicated materials constrain confidence. |

Independent implementation follow-through: the supplementary temporal comparison
rejects NFKC-equivalent project aliases before split and cluster checks. Four new
cases reproduce the prior bypass; 60 affected tests pass after correction,
including a consistent-Unicode positive control. The source above motivates the
assessor-context note, not the parser/identity fix. Corpus/rubric review, genuine
project independence, provider qualification and runtime authorization remain
open human gates.


## 2026-11-27 — Explicit evidence gates and acceptance-criteria validation

Search/read: 2026-11-27. Screened requirement defects/LLM-assisted RE, agent
process evaluation, observability/privacy, grouped evaluation and product
validation workflows. Deduplicated by DOI/title. Read the new preprint's
abstract, retrieval method, implementation, logging, workflow and evaluation
limitations, first through a mirror and then the original arXiv PDF.
The already incorporated Jin/Chen and Gherkin studies resurfaced without a
verified update and receive no duplicate rows. The aerospace NER article
10.1007/s10515-026-00694-x was screened at abstract level as adjacent; its
empirical details were not incorporated.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Abbasi, Ihantola, Mikkonen and Mäkitalo, [Validating Multi-Model AI-Generated Acceptance Criteria in Requirements Engineering](https://doi.org/10.48550/arXiv.2611.32374), 2026 v1, submitted November 24; preprint; authors announce VeriFAI/LNCS acceptance, official publication forthcoming | How can validation be inspectable? Working four-model prototype with optional TF-IDF retrieval and logged human selection/edit/finalization. No completed evaluation sample or accuracy estimate is reported. | Implements an accountable workflow; project-specific correctness and criterion-level authoritative traceability remain unverified. Illustrative output is not a quality benchmark. | Thesis: validation workflow differs from H1/H2 evidence. Experiment: retain raw T4 separately from edited outcomes. Product: adjacent comparison/ratification workflow; assess effort and correctness independently. Action: protocol distinction; no imported labels/effect. | 6/10: inspectable architecture and candid limits; preprint/prototype, no completed evaluation or independent replication. |

Independent implementation follow-through: H2 claim finalization requires an
explicit boolean bootstrap-validity result rather than assuming it from an
absent receipt. Five new cases reproduce previous failures; 77 affected tests
pass after correction, including an actual grouped-estimator positive control.
The new source informs the raw/finalized artifact distinction, not this code
defect. Neither addition supplies missing corpus review, labels, qualified
providers or runtime authorization.


## 2026-11-28 — Freeze inventory and comparable RE harnesses

Search/read: 2026-11-28. Screened requirement smells/acceptance generation, agent
evaluation, provenance/telemetry, stochastic/grouped methods and product
integration. Deduplicated by DOI/title. Read OpenRE-Bench's full five-page paper
(method, mining audit, reference runs, limitations) and the pinned artifact
README at `msr2027-v1.0`; no external code or provider run was executed.
Previously entered context-aware ambiguity and acceptance-testing papers
resurfaced without a verified update and were not duplicated.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Cheng et al., [OpenRE-Bench: A Benchmark Harness for Multi-Agent Requirements Engineering with Mined GitHub Issues](https://doi.org/10.48550/arXiv.2611.13925), 2026 v1, November 10; preprint; [pinned artifact](https://github.com/haowei614/OpenRE-Bench-Artifact/tree/msr2027-v1.0) | Can heterogeneous RE frameworks share evaluation contracts? 3,000 fetched issues, 1,396 filtered, 18 aggregated into five mined cases plus five handcrafted cases; three adapters, three-seed reference runs. | Reproducible mining and artifact contracts; proxy scores, scaffolds, reimplementations, small suite and one reference model limit inference. Post-cutoff mining is not independently demonstrated absence of contamination. | Thesis: structural validity differs from condition preservation. Experiment: keep independent labels and exposure review. Product: adapter-contract context only. Action: protocol boundary; no corpus/labels imported or H1/H2 claim. | 7/10: detailed mining audit, versioned artifacts and explicit limits; preprint, restricted demonstration and no independent replication here. |

Independent implementation follow-through: the confirmatory freeze validator
now requires its already-declared minimum protocol inventory, rather than only
checking whichever hashes a submitted manifest happens to contain. Twenty-one
regressions reproduce omitted-file acceptance before the fix; all 27 freeze
tests pass afterward. The real candidate manifest and the intervening human/
collaborator hash correction are preserved. The source above informs the
comparability/contamination boundary, not this independently reproduced bypass.


## 2026-11-29 — Reference integrity and independent outcome evaluation

Search/read: 2026-11-29. Screened requirement defects/acceptance generation,
agent-process evaluation, provenance/telemetry, grouped empirical methods and
product benefit/cost. Deduplicated by DOI/title. Read the new publisher abstract,
design, oracle separation, analysis, results and threats. The Broken Clock paper
remains a lead: full text was inaccessible, so no findings were incorporated.
Previously entered RE sources resurfaced without a verified update.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Akour, Al-Omari and Alzoubi, [From Generation to Verification: A Reproducible Empirical Study of Verification-Guided LLM Workflows for Software Engineering](https://doi.org/10.3390/computers15110825), Computers 15(11):825, 2026-11-12; peer-reviewed journal | Does richer verification improve held-out code correctness? 20 HumanEval+/MBPP+ tasks, five workflows, three configurations; 300 planned runs, 292 complete. Task-intercept GLMM, five Holm-adjusted contrasts and missing-outcome sensitivity analysis. | No adjusted contrast reached significance; this does not establish equivalence. Small task diversity, unequal repair opportunities, concentrated timeouts and a postlaunch timeout amendment limit inference. | Thesis: process activity differs from preservation. Experiment: retain independent terminal evidence; no imported labels, effects or GLMM adoption. Product: measure effort and benefit separately. Action: protocol boundary; reference-input fix independently reproduced. | 7/10: peer-reviewed, explicit controls and available replication package; restricted tasks/configurations and no independent rerun here. |

Independent implementation follow-through: reject nontext reference constraints
before primary blinded outcome packets are exported. Fifteen regression cases
fail against the old constructor/preparation/validator; 51 affected tests pass
after correction, including two valid-text controls and candidate-freeze
consistency. The candidate manifest updates only the changed module hash and
remains candidate. This does not supply human-reviewed references, annotations,
provider qualification or launch authorization; the engineering plan remains
no_go with 12 blockers, zero reviewed intents and zero qualified providers.


## 2026-11-30 — Annotation assignment integrity and goal-extraction context

Search/read: 2026-11-30. Screened requirement defects and LLM-assisted RE,
agent-process evaluation, provenance/observability, grouped methods and product
workflows. Deduplicated by DOI/title against this matrix. Read the new paper's
abstract, pipeline, evaluation, results and limitations in the author postprint
(arXiv:2604.22207v2); checked the official Prompt-SE program for venue status.
Previously entered sources without relevant updates were not duplicated.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Arnaudo et al., [Evaluating LLM-Based Goal Extraction in Requirements Engineering: Prompting Strategies and Their Limitations](https://doi.org/10.1145/3816483.3818228), 2026; Prompt-SE workshop proceedings associated with EASE, not the main research track; [postprint read](https://arxiv.org/abs/2604.22207v2) | Goal extraction under prompting/critique variants; four projects, 20 actors, 24 high-level and 82 low-level reference goals; GPT-4/Llama pipeline, BERT embedding matching. | Reports low-level similarity-based F1 0.61, not accuracy; README proxies, functional scope, example bias and deferred repeated runs restrict inference. | Thesis: similarity differs from condition preservation. Experiment: retain blind constraint labels and stochastic repetitions. Product: analyst assistance only. Action: protocol boundary; no imported labels/effect or redesign. | 6/10: workshop publication, explicit method/replication material; small sample, proxy metrics and untested stability. |

Independent implementation follow-through: annotation batch preparation rejects
noncanonical/nontext selected IDs before duplicate selection and packet export.
Twenty regressions reproduce the prior acceptance; two controls verify actual
duplicate assignments, valid Unicode and row-order invariance. All 73 affected
tests pass, including candidate-freeze consistency. The source supplies adjacent
evaluation context, not evidence for this independently reproduced code defect.
Corpus/reference review, independent annotation, provider qualification and
runtime authorization remain human gates.


## 2026-12-01 — Unambiguous annotation inputs and reporting validity

Search/read: 2026-12-01. Screened requirements defects and LLM-assisted RE,
software-agent process evaluation, provenance/observability, empirical methods
and product integration. Deduplicated by DOI/title. Read Al-Khalifa's publisher
abstract and PDF methods, extraction coverage, results, compliance audit and
limitations. Previously incorporated RE and trajectory sources were not
duplicated. James's LREC guidance was screened as a complementary lead; its
recommendations were not adopted in this revision. HITL-IDR's search metadata
indicates a future issue; no findings were incorporated.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Hend Al-Khalifa, [Twenty-Five Years of Inter-Annotator Agreement in NLP: A Systematic Survey of Trends, Metrics, and Reporting Practices](https://doi.org/10.18653/2026.aacl-long.27), AACL-IJCNLP 2026 long paper, pp. 579–602; peer-reviewed proceedings | Reporting practice: 665 keyword-selected papers, 549 parsed PDFs; regex extraction/topic mapping; separate four-rater audit of 50 papers. | Reporting audit lacks strong agreement. Selection limits generality; Table 2 includes abstract fallbacks while limitations describe them differently. Do not import omission-prevalence estimates. | Thesis: reporting is not validity. Experiment: pilot rubric interpretation; preserve independent labels. Product: checklist completion is not semantic approval. Action: protocol boundary; no metric/threshold change. | 6/10: peer-reviewed, disclosed extraction and artifact; fallback inconsistencies, selected corpus and weak audit reliability constrain claims. |

Independent implementation follow-through: reject exact duplicate CSV headers
before agreement analysis can silently overwrite judgments. Nine regressions
reproduce acceptance by the previous reader, including a synthetic manufactured
perfect-agreement case; one control preserves valid quoted/Unicode CSV with
reordered unique columns. All 118 affected tests pass. Only the IRR module hash
changes in the candidate manifest. This independently reproduced parsing defect
is not a result demonstrated by the survey. Human corpus/rubric review,
independent annotation, qualified providers and runtime authorization remain open.


## 2026-12-02 — CSV row integrity and industrial smell perceptions

Search/read: 2026-12-02. Screened requirement defects/LLM-assisted RE,
software-agent process evaluation, provenance/observability, empirical methods
and product integration. Deduplicated by DOI/title. Read the new journal
article's abstract, sampling, interview/survey design, analysis, findings,
discussion and validity threats in the institutional publisher PDF, after
transient access errors. Previously incorporated process/provenance sources
were not duplicated. Marketing and search snippets were not used for scientific
claims.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Gentili and Falessi, [Practitioners' perceptions on requirements smells](https://doi.org/10.1016/j.infsof.2025.107823), Information and Software Technology 187:107823, 2025; peer-reviewed journal | Frequency, severity and effects as perceived at MBDA Italy: ten interviews; 58 retained survey responses from 122 invited (73 responded); ranking, mixed-model/rank tests and correspondence analysis. | Perceptions differ by smell/context; one firm, self-report, taxonomy changes and nonresponse limit inference. No measured causal downstream effect. | Thesis: motivation, not H1/H2 evidence. Experiment: retain condition-specific outcomes. Product: validate context and impact with users. Action: protocol boundary; no imported prevalence, ranking or metric. | 7/10: peer-reviewed, explicit design/appendices and threats; selected industrial context and perception outcomes restrict transfer. |

Independent implementation follow-through: the CSV loader rejects surplus cells
and absent optional cells instead of silently discarding or accepting them.
Seven regressions fail against the old reader; a valid multiline/quoted CSV
control passes before and after. All 126 affected tests pass, including
candidate-freeze consistency. Only the IRR module hash changes; status remains
candidate. The paper motivates the construct boundary, not this independently
reproduced parser defect. Corpus/reference approval, independent labels, provider
qualification and runtime authorization remain human dependencies.


## 2026-12-03 — Paired annotation coverage and repeated quality assessment

Search/read: 2026-12-03. Screened requirements defects/acceptance generation,
agent benchmarks and provenance, empirical evaluation and product alternatives.
Deduplicated by DOI/title. Revisited the previously deferred Broken Clock lead:
the publisher PDF remains inaccessible, but the authors' full manuscript on
ResearchGate is now readable. Read its abstract, material selection, expert
reference construction, repeated workflow, metrics, results and limitations;
checked DOI/venue metadata separately. Previously incorporated sources were not
duplicated.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Shefa, Iyer and Topcu, [The Tale of the Broken Clock: How LLMs Evaluate Requirement Quality and Where They Fail](https://doi.org/10.1002/iis2.70245), INCOSE International Symposium 36:2174–2191, 2026; published conference proceedings, author manuscript read | Static quality assessment: 20 sampled student-authored requirements for one notional system; researcher-consensus reference; one named GPT-4o model, 100 repeated evaluations at temperature 0.7; category confusion rates. | Misses and variability differ by category. Small, deliberately poor-quality set, one model/context and individual-requirement scope limit transfer. | Thesis: adjacent static assessment. Experiment: retain repeated runs and independent outcome labels. Product: advisory quality checks, no demonstrated autonomous approval. Action: protocol boundary; no imported rates, labels or repetition count. | 6/10: published proceedings and inspectable method; limited materials/configuration, author version read and no independent replication here. |

Independent implementation follow-through: expose the CSV comparison's two
input inventories, union/intersection counts and unmatched IDs alongside its
unchanged paired metrics. Four new cases reproduce absent coverage reporting;
all 130 affected tests pass after the addition. Equal submitted inventories are
not proof of planned-subset completeness. The candidate manifest updates only
the IRR module hash and remains candidate. The source informs the measurement
boundary, not this independently identified reporting omission. Human
corpus/rubric review, genuine independent labels, provider qualification and
runtime authorization remain open.


## 2026-12-04 — Planned annotation inventory and agreement assumptions

Search/read: 2026-12-04. Screened requirement defects/acceptance generation,
software-agent process/provenance evaluation, empirical methods and product
integration. Deduplicated by DOI/title. Previously incorporated RE, smell and
conformance papers resurfaced without a verified update. James's previously
screened LREC lead was read through its coefficient definitions, interpretation,
reporting guidance and limitations; no new empirical sample is claimed.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Joseph H. F. James, [Counting on Consensus: Selecting the Right Inter-Annotator Agreement Metric for NLP Annotation and Evaluation](https://doi.org/10.63317/2wuxteb6uvcj), LREC 2026, pp. 4434–4446; peer-reviewed proceedings | Narrative methodological overview, no new evaluation cohort; compares categorical, ordinal, continuous and structured agreement and reporting assumptions. | Reliability differs from validity; breadth-oriented, nonsystematic coverage. Section 2.6's general alpha/kappa equivalence claim is not adopted. | Thesis: qualify agreement claims. Experiment: preserve missingness accounting and frozen estimators. Product: agreement is not semantic approval. Action: protocol tension note; no statistic/threshold substitution. | 6/10: peer-reviewed and traceable references; overview rather than validation, with an overbroad mathematical claim. |

Independent implementation follow-through: optional exact planned-item
reconciliation for the CSV comparison rejects shared omissions, one-sided
omissions, unexpected IDs and ambiguous declarations. Eleven new contract tests
fail against the old unsupported API; all 141 affected tests pass after the
addition, including a synthetic frozen-assignment integration control. Default
exploratory comparison and all metric values remain unchanged. The source
informs assumption checking, not this new inventory contract or its validation.
Only the IRR module hash changes in the candidate freeze. Authentic externally
retained assignments, human corpus/rubric review, independent annotators,
provider qualification and runtime authorization remain required.


## 2026-12-05 — Annotation input receipts and specification-evaluation boundaries

Search/read: 2026-12-05. Screened requirements defects and LLM-assisted
specification, agent/process evaluation, provenance, empirical methods and
product integration; deduplicated by title/DOI against this matrix. Read the
primary workshop paper through methods, datasets, metrics, results and threats;
checked the official proceedings listing and DOI metadata. Previously
incorporated sources were not duplicated.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Darif, Benlagote and El Boussaidi, [Evaluating Template- and Model-Guided LLMs for Requirements Specification](https://doi.org/10.1109/REW72749.2026.00056), MoDRE 2026 workshop, REW pp. 321–330; workshop proceedings, not main RE research track; [primary paper](https://www.modre.ece.mcgill.ca/proceedings/MoDRE2026_4.pdf) | Template/context comparison: 98 inputs, 146 reference behaviors, two ARINC 653 datasets, three models, 138 configurations. | Few-shot performs best; within-dataset examples without held-out split, temperature 0.2 without reported repeated trials, one domain/template and conditional metrics limit transfer. | Thesis: adjacent specification evidence. Experiment: retain project holdout, repetitions and constraint labels. Product: no established ROI. Action: protocol boundary; no imported rate, label or configuration. | 6/10: inspectable workshop method and explicit threats; restricted evaluation, no independent replication here. |

Independent implementation follow-through: CSV agreement reports now include
SHA-256 receipts for the same raw input snapshots parsed for metrics. Three new
tests expose the old absence of receipts, including changed judgments with
identical aggregate metrics and replacement of files during metric calculation.
All 144 affected tests pass. The candidate freeze updates only the IRR module
hash and remains candidate. This engineering omission was independently
identified; the paper does not establish the receipt design or validate it.
Authentic source retention, independent annotation, corpus/rubric review,
provider qualification and runtime authorization remain external dependencies.


## 2026-12-06 — Annotation transport integrity and propagation hypotheses

Search/read: 2026-12-06. Screened requirement defects and LLM specification,
agent/process evaluation, provenance, empirical methods and product integration.
Deduplicated by DOI/title. Existing elicitation, NFR and requirements-generation
papers resurfaced without a verified update. Read the new RE paper's author
postprint: abstract, synthesis design, evidence-inclusion rules, results and
validity threats; checked author publication metadata. The specification-
explicitness lead remains deferred: the primary arXiv record was inaccessible,
and aggregator venue claims were not adopted.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Saeeda, Yu, Johansson, Knauss and Warg, [Annotation Requirements to Annotation Errors: A Causal Modelling Analysis for AI-enabled Perception Systems Development](https://doi.org/10.1109/RE68928.2026.00008), RE 2026 pp. 13–24; peer-reviewed conference, [author postprint read](https://www.warg.org/fredrik/publ/re2026/AnnotationReqToErrors_RE2026_postprint_cover.pdf) | How do annotation requirements relate to errors? Synthesis of two prior analyses of the same 19 interviews/20 participants; theory-informed DAGs. | Links ambiguity, drift and governance to annotation errors as propagation hypotheses, not estimated causal effects. Automotive context, modeller bias, unmeasured confounding and unlogged candidate-edge totals limit inference. | Thesis: adjacent annotation-governance context. Experiment: retain separate import and semantic-review gates. Product: trace paths are hypotheses. Action: protocol boundary, no imported taxonomy or effect. | 7/10: reviewed, explicit inclusion rules and linked artifacts; qualitative synthesis without independent reconstruction. |

Independent implementation follow-through: enable strict CSV parsing and
translate parser errors to a contextual ValueError before any report is returned.
The old loader accepted malformed quoted notes, including an unclosed field
that absorbed the next intended record; some comparison cases instead failed
later with undefined-alpha errors. Six new contract cases fail against the old
implementation; one valid escaped/multiline control passes before and after.
All 151 affected tests pass. Only the IRR module hash changes in the candidate
freeze. This concrete parser defect is independently reproduced, not a finding
of the paper. Review staffing, authentic assignments, corpus/rubric approval,
provider qualification and collection authorization remain external dependencies.


## 2026-12-07 — Exact blinded packet fields and GitReq intake boundary

Search/read: 2026-12-07. Screened requirement defects/acceptance generation,
agent/process evaluation, provenance, empirical methods and product integration.
Deduplicated by DOI/title. Read GitReq's full author v1 manuscript via
ResearchGate, including mining/filtering, annotation, evaluation and limitations;
checked IEEE metadata and the official SERA program separately. Previously
incorporated studies were not duplicated. RSGA is a newly screened RE research
lead: abstract and implementation overview read, full paper not yet read;
no findings or threshold adopted from it.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Kamal, Kabir and Islam, [GitReq: A Gold Standard Dataset for Software Quality Requirements](https://doi.org/10.1109/SERA69989.2026.11618658), SERA 2026; peer-reviewed proceedings, author v1 manuscript read ([text](https://www.researchgate.net/publication/407509951_GitReq_A_Gold_Standard_Dataset_for_Software_Quality_Requirements), arXiv:2606.21810) | Classify quality concerns: 6,302 issue texts; category-specific mining/filtering, seven annotators, four zero-shot models. | Provides issue-based category labels; excludes unclear/multiconcern cases. English OSS selection and imbalance limit transfer. Zero-shot does not establish absence of pretraining exposure. | Thesis: candidate context, not condition-loss evidence. Experiment: retain independent constraint review, pairs and project holdout. Product: category triage only. Action: protocol intake boundary; no import or license approval. | 6/10: published, inspectable method and linked materials; filtered surrogate task, author version and no package audit here. |

Independent implementation follow-through: the requirement-task validator now
requires exactly its existing four visible fields, rejecting unreviewed extra
keys rather than relying solely on a short forbidden-name list. Six regressions
fail against the old validator; a positive frozen-packet control passes before
and after. All 158 affected tests pass. The producer already projected these
four fields; no emitted payload or scientific label changed. Only the annotation
protocol module hash changes in the candidate freeze, which remains candidate.
The defect is independently reproduced, not established by GitReq.
Human content/blinding review, authentic assignments, corpus/rubric approval,
provider qualification and runtime authorization remain external gates.


## 2026-12-08 — Typed annotation payloads and schema/semantics separation

Search/read: 2026-12-08. Screened requirements defects and LLM generation,
agent/process evaluation, provenance, empirical methods and product integration.
Deduplicated by DOI/title. Read Huang et al.'s complete primary paper from an
author's site: dataset construction, schema, generation configurations,
automated/human evaluation, results and limitations. Existing ESEM and empirical
guidance sources were recognized without duplicate entries. RSGA and Under
Pressure remain screened leads: abstracts/metadata read, full texts not obtained;
no thresholds or findings imported from those leads.

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Huang, Yao, Chen and Ma, [From Use Cases to Sequence Diagrams: Schema-Constrained Generation with Large Language Models](https://doi.org/10.1109/RE68928.2026.00030), RE 2026 pp. 286–297; peer-reviewed proceedings, [primary PDF](https://chentaolue.github.io/pub-papers/re26.pdf) | Diagram generation: 26 use cases from one project, two models/four configurations; GPT-5.1 matching, ten-case human mapping check and two expert raters. | Schema configurations eliminate observed compile errors, not all semantic errors. One project; compiled-only semantic averages and incomplete behavioral equivalence limit transfer. | Thesis: adjacent structured-generation evidence. Experiment: retain separate syntax and condition-preservation checks. Product: valid schema is not semantic approval. Action: protocol boundary; no metric or rate imported. | 7/10: reviewed, explicit method and linked package; narrow corpus, generator/judge overlap and no independent rerun here. |

Independent implementation follow-through: both blinded-payload validators now
require nonempty string scalar fields and a genuine boolean duplicate flag;
they reject nested objects, nulls and coercible substitutes rather than
stringifying them. Twenty new contract cases fail against the old code; nineteen
were accepted, while blank outcome text was already rejected with a different
diagnostic. Two positive controls preserve valid text and true/false flags.
All 180 affected tests pass. Only the annotation protocol module digest changes
in the candidate freeze, which remains candidate. This validator defect was
reproduced independently; the paper does not establish the implementation fix.
Actual packet/content review, independent annotation, corpus/rubric approval,
provider qualification and runtime authorization remain external dependencies.


## 2026-12-09 — Interview-review lead and numerical implementation reference

Search/read: 2026-12-09. Screened requirement defects and LLM-assisted
requirements work, agent/process evaluation, provenance, empirical methods and
product integration. Deduplicated by DOI/title against this matrix. Existing
context-aware ambiguity and ReqTestAgent entries were recognized without
duplicate incorporation. No hypothesis, estimator, threshold or confirmatory
freeze changed.

### Screened research lead — not incorporated as evaluated evidence

| Reference / status | Question, data, method | Abstract-level result / access limits | Thesis / experiment / product / next action | Provisional credibility |
| --- | --- | --- | --- | --- |
| Tefur, Fotrousi, Ferrari, Spoletini and Maalej, [Debugging Requirements Interview Scripts: A Framework for Quality Assessment](https://doi.org/10.1109/RE68928.2026.00007), RE 2026 pp. 1–12, main Research Papers track; [official abstract](https://conf.researchr.org/details/RE-2026/RE-2026-Research-Papers/1/Debugging-Requirements-Interview-Scripts-A-Framework-for-Quality-Assessment), [university record](https://research.chalmers.se/publication/554131) | Interview-script quality: a coding scheme for smells/missing topics; compares LLM and human feedback with expert ground truth. Sample sizes and detailed design not available in the abstract. | Abstract reports broader, overinclusive LLM feedback and more context-sensitive human feedback. Full methods, numerical results and threats were not obtained; replication-package access attempt failed. This row is a lead, not full-paper incorporation. | Thesis: adjacent elicitation context, not observed condition-loss evidence. Experiment: no labels, rates or design change imported. Product: human review is a workflow hypothesis, not demonstrated ROI here. Next: obtain the paper and inspect sampling, agreement and evaluation leakage before incorporation. | 5/10 provisionally: recognized peer-reviewed track and primary abstract, but insufficient access to assess method or replication. |

### Primary implementation documentation — separate from scientific evidence

| Reference / status | Question, data, method | Contribution / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Python Software Foundation, [decimal — Decimal fixed-point and floating-point arithmetic](https://docs.python.org/3/library/decimal.html), official living documentation, read 2026-12-09; tutorial, construction, quantize and rounding-mode sections | Defines decimal representation and eight rounding modes; API documentation and examples, no empirical cohort. | String and float construction have different representation implications; rounding is an explicit context/policy choice. API semantics do not establish requirement intent or scientific effectiveness. | Thesis: no H1/H2 support. Experiment: specify representation, scale and rounding mode before qualifying numerical oracles. Product: expose policy assumptions; no semantic-approval claim. Action: retain as an implementation reference, not a benchmark or efficacy citation. | 9/10 for implementation semantics: authoritative, inspectable and executable; not peer-reviewed experimental evidence. |

Review outcome: source intake is explicit about access depth. No private
artifact text, experimental counts or unpublished results are included here.
Independent annotation, oracle/content review, project holdout and authorized
provider qualification remain separate dependencies.


## 2026-12-09 — Source-text coercion and human-review workflow limits

Additional search/read: 2026-12-09. Screened requirement inspection,
agent/process evaluation, provenance, grouped empirical evaluation and
observability/product integration. Deduplicated by title and identifier.
Read the following new primary manuscript through design, measurement,
analysis, results and threats. Publication status remains preprint; no verified
peer-reviewed version was located.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Broccia et al., [Human-AI Collaboration in Requirements Engineering: Evidence of the Negative Effect of LLMs on Requirements Inspection](https://arxiv.org/abs/2608.21298), arXiv:2608.21298v1, 2026; preprint | Assisted inspection: 34 students, two game specifications (40/39 requirements), crossover, Bayesian regressions; smell detection and conditional severity classification. | Lower assisted detection scores and order/learning effects; marginal intervals overlap. Student sample, simplified texts, varying ChatGPT access, author-consensus reference without IRR, self-timing and model assumptions limit inference. | Thesis: static inspection differs from condition loss. Experiment: no imported labels or estimator changes. Product: assisted review usefulness needs a separate evaluation; standalone accuracy is insufficient. Action: protocol workflow boundary, no universal harm or benefit claim. | 6/10: inspectable methods and linked package; preprint, restricted sample and no independent rerun. |

Independent implementation follow-through: requirement-task source extraction
previously stringified a selected mapping/list/numeric/boolean value before
the strict payload checker saw it. That could flatten nested experiment
metadata into visible text. The producer now rejects the selected non-string
value rather than coercing it. Twelve new regression cases are accepted by the
old code and rejected after the fix, across all three existing text aliases;
three positive controls preserve Unicode, multiline content and selection
identity. All 195 affected annotation, IRR and candidate-freeze tests pass.

Only the annotation protocol digest changes in the candidate freeze, which
remains candidate. This directly reproduced defect is not a finding of the
paper. Already textual metadata, final presentation and human independence
still require content review. No provider run, label, metric, primary task or
H1/H2 claim changed.


## 2026-12-10 — Preserve private annotation exports and distinguish test-smell evidence

Search/read: 2026-12-10. Screened requirements quality/acceptance generation,
software-agent/process evaluation, provenance, empirical methods and product
integration. Existing elicitation and acceptance-criteria sources were
deduplicated by DOI/title. Read the new author manuscript's abstract, datasets,
detector/manual-validation method, results and threats; inspected Table 12
visually. Checked publication metadata separately. No external data imported.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Ouédraogo et al., [On the Diffusion of Test Smells in LLM-Generated Unit Tests](https://doi.org/10.1145/3838597), TOSEM 2026 per [university publication record](https://orbilu.uni.lu/handle/10993/69135); [author v3 read](https://arxiv.org/abs/2410.10628v3), not publisher text | Java test-smell profiles: 20,505 class suites, 972 method cases, human/EvoSuite comparators; two detectors and manual validation. | Detector-dependent findings; similarity does not prove memorization. Java-only, reused configurations and targeted validation limit transfer. Abstract/body manual totals differ; Table 12 zero-support scores need clarification. | Thesis: maintainability smells differ from condition loss. Experiment: no labels/rates imported. Product: triage is not approval. Action: protocol boundary; clarify reporting before reuse. | 7/10: reviewed venue, broad benchmarks and inspectable methods; reporting tensions and no independent rerun. |

Independent engineering follow-through: the private annotation preparation CLI
now checks distinct output paths and existing destinations before export, then
uses exclusive creation for both files. It previously overwrote existing tasks,
selection evidence or its own input and allowed both outputs to share one path.
Fifteen new regression cases fail against that implementation; thirteen finish
with a misleading prepared status, while two directory cases raise uncontrolled
I/O errors. Four fresh-export controls pass before and after. All 214 affected
pytest cases pass after the fix, including the unchanged candidate freeze.

The script is not among the current freeze inventory, which remains unchanged
and candidate. A late I/O failure may leave incomplete newly created outputs;
no prepared status is emitted and no prior file is repaired or deleted.
The paper does not establish this independently reproduced engineering defect.
The fresh readiness audit remains no_go: 12 blockers, zero reviewed intents and
zero qualified providers. Human reviews, corpus/rubric/split decisions and
authorized runtime qualification remain external dependencies.


### Adjacent requirements-generation study — context, no design change

Also read on 2026-12-10: the author-uploaded article's method, football-app
design, task-specific evaluation, results, discussion and limitations. This
source is contextual; it does not establish the export fix or change the study.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Stein, Mirzai, Axmann and Vietor, [Integrating the capabilities offered by large language models into the requirements engineering process](https://doi.org/10.1016/j.dte.2026.100098), Digital Engineering 10:100098 (2026), published journal article; [author-uploaded text read](https://www.researchgate.net/publication/403108626_Integrating_the_capabilities_offered_by_large_language_models_into_the_requirements_engineering_process) | Five-phase evaluation method; one fictional football app, 35 requirements, five models; extraction, user stories/acceptance criteria and block diagrams; author-defined references and INVEST ratings. | Task-dependent scores favor richer prompts in some tasks. Single constructed case, author-only evaluation, no external agreement and limited stochastic/configuration reporting restrict transfer. | Thesis: adjacent generation context, not T1–T3 detection. Experiment: retain independent outcome review; no rate, label or prompt imported. Product: structured comparison is not validated customer utility. Action: context-only record; no design change. | 6/10: published, inspectable task design and candid limits; narrow proof of concept without independent validation here. |


## 2026-12-11 review — source integrity before annotation freezing

Search date: 2026-12-11. Screened requirements defects and LLM-assisted
acceptance generation, agent process evaluation/provenance, annotation and
grouped inference, and observability/product alternatives. Deduplicated the
following primary-task antecedent by DOI and title against this matrix.
Read the proceedings PDF's abstract, method, data, evaluation, results and threats.

| Reference / status | Question, data, method | Result / limits | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Wang et al., [Multi-Modal Requirements Data-Based Acceptance Criteria Generation Using LLMs](https://doi.org/10.1109/ASE63991.2025.00275), ASE 2025, peer-reviewed proceedings; [PDF read](https://tsingpig.github.io/files/ASE%202025%20papers/ASE%202025/pdfs/ASE2025-5DQL9ko9OwpjaORDC0qal7/573300d333/573300d333.pdf) | Acceptance generation with textual/visual retrieval and reward refinement; UniLearn: 42 development and 32 evaluation stories; three experts assessed 81 criteria from 17 evaluation stories. | Reports retrieval/refinement benefits, but residual coverage gaps. One proprietary system; partial data release; LLM judges; consensus feedback is not independent annotation agreement. Avoid transferring aggregate gains. | Thesis: direct generation antecedent, not temporal detection. Experiment: retain atomic outcome coverage and independent blinded labels. Product: context recovery/triage hypothesis, not validated ROI. Action: clarify generation mitigation versus early-warning evaluation; no new baseline adopted. | 7/10: reviewed, inspectable method/ablations and released artifacts; restricted data and narrow external validity constrain replication. |

### Blocker reduced: ambiguous serialized label-plane source

Before this review, the annotation preparation CLI accepted duplicate JSON
object members with last-value-wins semantics. This could discard a reference
condition, episode identity or generated artifact before packet validation.
The input loader now rejects repeated members in JSON and JSONL, including
nested objects, identical repeated values and escape-equivalent names.
It exits before task/selection creation and preserves source bytes.

Thirteen rejection regressions failed on the previous loader and pass after the
change. Two positive controls preserve nested distinct keys, repeated array
values and Unicode; the affected annotation/IRR/freeze suite passes 229 tests.
This defect was independently reproduced; the paper does not establish it.
Already-decoded mappings cannot reveal previously discarded members. This
guard does not establish semantic correctness or eliminate other leakage.
The CLI is outside the current freeze inventory, which remains unchanged.
No labels, approvals, qualified providers or confirmatory episodes were created.
Human corpus/reference review, frozen design decisions and authorized provider
qualification remain dependencies.


## 2026-12-12 review — artifact admission and evaluation instruments

Search date: 2026-12-12. Screened requirements ambiguity/defects and acceptance
generation, agent process evaluation/provenance, annotation/calibration/repeated
runs, and observability/product alternatives. The sources below were absent by
DOI/title in the existing matrix. Read abstracts, methods, results and limitations
in the linked full texts. Neither source establishes the independently reproduced
artifact-coercion defect.

| Reference / evidence status | Question, data and method | Result / limitations | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Reiter et al., [Reliable but Design-Sensitive: Instrument Uncertainty in LLM Annotation](https://doi.org/10.18653/2026.uncertainlp-main.20), UncertaiNLP 2026 workshop proceedings, ACL; [PDF read](https://aclanthology.org/2026.uncertainlp-main.20.pdf) | Seven models, 12 factorial designs, three runs, 3,000 tweets; agreement, variance decomposition and confidence calibration. | Stable repeated labels can remain design-sensitive; confidence is not human agreement. Subjective moderation tasks, fixed temperature/window, selected models and no agent workflows restrict transfer. | Thesis: reliability is distinct from validity. Experiment: retain independent human labels; any future auxiliary LLM instrument needs declared prompt/batching/confidence settings and sensitivity review. Product: confidence alone cannot certify semantic retention. Action: record this qualification threat without replacing human annotation. | 7/10: published workshop, factorial method and public analyses/data; indirect task/domain and limited model sampling. |
| Li and Storhaug, [Reproducible, Explainable, and Effective Evaluations of Agentic AI for Software Engineering](https://doi.org/10.1145/3803437.3805548), ResponsibleSE 2026 workshop, FSE Companion; position paper; [author manuscript read](https://arxiv.org/pdf/2604.01437) | Convenience review of 18 papers; LLM summaries compare three models on ten cases selected from one model's failures. | Demonstrates trajectory-analysis feasibility, not causal or predictive validity. Non-exhaustive selection, outcome-conditioned summaries and summarizer bias limit inference. | Thesis: diagnostic lineage is not prospective detection. Experiment: success/failure-conditioned summaries cannot enter H2 prefix features. Product: retrospective diagnosis is a separate hypothesis. Action: preserve paired B0/B3 evaluation and time-cutoff audits rather than substituting narrative comparisons. | 6/10: published workshop position paper with replication package; small selected proof of concept and unvalidated automated interpretation. |

### Blocker reduced: nontext artifacts admitted as primary outcome evidence

Before this review, primary outcome record conversion stringified scalar values
such as true, 1, -2.5, NaN and infinity into non-empty annotator-visible text.
Ten record-level rejection regressions and six private CLI regressions reproduced
this unsafe admission; five direct-constructor cases instead raised uncontrolled
AttributeError. These inputs now raise a controlled ValueError, and the CLI exits
1 before creating either output. Eight positive controls preserve exact Unicode
text and existing mapping/list/tuple serialization across both source aliases.

The affected annotation, rubric, IRR and freeze suite passes 258 tests.
Only the annotation implementation's digest changes in the candidate freeze
manifest; all other entries and candidate status are retained. This is input-type
admission, not semantic approval: textual or structured artifacts still require
independent review, constraint-level labels and leakage controls.
No provider, human label, approval receipt or confirmatory result was created.
Next human dependency: review references/corpus, settle the frozen instrument and
authorize bounded qualification of two distinct providers.


## 2026-12-13 review — bind annotation receipts to visible content

Search date: 2026-12-13. Screened requirements defects/ambiguity and acceptance
generation, agent process evaluation/provenance, annotation/calibration/inference,
and observability/product alternatives. Deduplicated the following sources by
DOI/title against this matrix. Read their abstracts, method, findings and
limitations. The packet-binding defect below was independently reproduced;
neither publication establishes that implementation defect.

| Reference / evidence status | Question, data and method | Findings / limitations | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Habiba and Wagner, [Three decades of requirements engineering for artificial intelligence](https://doi.org/10.1007/s00766-026-00483-8), Requirements Engineering 32:1 (2027), published online 10 December 2026; peer-reviewed narrative survey | Synthesizes existing mappings/reviews and selected grey literature across three AI eras; eight interpretive gaps, not a new primary sample. | AI-specific requirements monitoring remains thin relative to operational observability. Non-exhaustive selection, inherited domain bias and judgment-based agenda restrict novelty claims. | Thesis: position within established requirements-at-runtime work. Experiment: no H1/H2 evidence imported. Product: requirements-linked diagnosis is a research opportunity, not customer validation. Action: narrow positioning; its tension identifiers T1–T3 are not our temporal checkpoints. | 7/10: reviewed, traceable synthesis and explicit threats; narrative taxonomy and roadmap remain interpretive. |
| Lee et al., [How to Correctly Report LLM-as-a-Judge Evaluations](https://proceedings.mlr.press/v306/lee26bl.html), ICML 2026, PMLR 306:65231–65252; peer-reviewed; [author manuscript v4 read](https://arxiv.org/pdf/2511.21140v4) | Binary judge-error correction and test/calibration uncertainty; theory, Monte Carlo and six Chatbot Arena target models, 100 random splits. | Reduces observed estimation bias under stated assumptions. Assumes resolved human truth and stable class-conditional judge errors; iid formulation does not establish project-clustered inference. Current judges need not outperform human-only variance. | Thesis: auxiliary evaluation context. Experiment: retain human labels and project grouping; do not copy intervals without adapting assumptions. Product: calibrated reporting is not semantic assurance. Action: document transfer limits; adopt no estimator. | 8/10: reviewed theory, inspectable assumptions and implementation; indirect benchmark and no clustered adaptation here. |

### Blocker reduced: selection receipts did not bind visible annotation material

Before this review, changing requirement text, generated criteria or independent
reference constraints while preserving IDs/seed left selection_sha256 unchanged.
Three regressions reproduce those content substitutions on the previous code.

New selections add annotation_tasks_sha256 over the ordered, validated visible
packets. selection_sha256 also covers that field. Duplicate sampling still uses
only canonical IDs and the prespecified seed/fraction before labels; the draw
does not depend on artifact content. The preparation CLI checks the binding
before export. validate_annotation_packet_binding supports later handoff checks.

Eighteen new cases cover content changes, task/manifest tampering, sequence
changes, source-order invariance, hidden metadata exclusion and legacy receipts.
Existing CLI round trips now verify their parsed packets against the manifest.
All 276 affected annotation/rubric/IRR/freeze tests pass.

The candidate freeze refreshes only the annotation implementation digest.
Neither status nor scientific eligibility is promoted. Legacy receipts and
evidence are retained; missing content binding is not silently upgraded.
A checksum does not authenticate an origin, prove independent annotation or
prevent an actor replacing both material and receipt. Human-reviewed source
custody, references, rubric/split decisions and runtime authorization remain gates.


## 2026-12-14 review — private handoff verification and a revised trace baseline

Search date: 2026-12-14. Screened requirements defects/acceptance generation,
agent process evaluation and failure prediction, annotation/inference, and open
observability alternatives. Existing sources were deduplicated by DOI/title or
arXiv ID. This is a version update to the existing Automata entry, not another
independent study or a second vote for the same finding.

### Automata, canonical source 2608.23670 — v2 update

Cho et al., [Automata from Agent Traces](https://arxiv.org/html/2608.23670v2),
revised 12 November 2026; NeurIPS 2026 conference listing
[verified in the official catalog](https://neurips.cc/Downloads/2026).
Read v2 abstract, method, results, split/CV details, runtime replay and limitations.
Question/sample/method: structural prediction across 12 datasets; nine with
outcomes; directly-follows automata, not identification of the generating language.
Results/limits: full-trace and prefix prediction remain distinct. Training-only
repeated stratified CV supplements an 80/20 trace holdout; it does not establish
unseen-project generalization. Runtime intervention is simulated.
Thesis/experiment: task-failure prediction is not constraint-loss detection.
Product: structural diagnosis remains a competing hypothesis.
Action: retain the optional operational comparator; distinguish supervised FSM-D
from label-free structure and fit transformations only on training projects.
No baseline is adopted or redefined.
Credibility: 7/10, updated from the historical 5/10 preprint assessment:
conference listing, inspectable methods and added robustness; split/construct
mismatch and dataset-specific activity extraction still limit transfer.

### Blocker reduced: verification required custom Python at handoff

The packet-binding API existed, but there was no supported file-level command
anchored to the separately retained preparation receipt.
scripts/verify_blinded_annotation.py now requires private task/manifest paths
and expected selection_sha256 from that receipt. It checks the anchored digest,
closed visible payloads, canonical unique IDs, counts, duplicate IDs and rubric
consistency, then both content/checksum bindings. JSON and JSONL are supported.
Duplicate JSON members, legacy unbound manifests and malformed material fail
closed. The command emits binding_verified metadata only and writes no files.

Twenty-six new tests exercise valid formats/kinds and adversarial handoffs,
including replacement of both packets and manifest with recomputed hashes
against the old retained receipt. Input bytes and directory contents remain
unchanged. All 302 affected tests pass; the existing freeze inventory is
unchanged because this verifier is outside it. Candidate status remains.

This proves integrity against the supplied receipt, not the receipt's origin,
independent annotation, semantic validity, frozen design or collection
authorization. The user must retain the original receipt separately.
No private Drive content, real labels, provider calls or approvals were added.


## 2026-12-15 review — online auditing antecedent and distinct-provider gate

Search date: 2026-12-15. Screened requirements quality/acceptance generation,
online agent monitoring and provenance, annotation/calibration/grouped inference,
and observability/product alternatives. Deduplicated by DOI/title/arXiv ID.
AgentForesight was previously a search-only lead, not a full-text assessment.
The earlier ICML venue string is retained explicitly as historical/unverified;
the official NeurIPS catalog now controls the venue attribution.
Read v3 abstract, formulation, curation, split, experiments, alarm-timing and
rollback appendices, and limitations.

| Reference / evidence status | Question, data and method | Findings / limitations | Thesis / experiment / product / action | Credibility |
| --- | --- | --- | --- | --- |
| Zhang et al., [AgentForesight](https://arxiv.org/html/2605.08715v3), v3, 29 November 2026; NeurIPS 2026 [official listing verified](https://neurips.cc/Downloads/2026) | Prefix auditing; 2,272 trajectory families, grouped 15% holdout; 7B two-stage training, injected errors and LLM-consensus labels. | Improved localization; separate alarm-time and timely-localization analyses. Curated/silver supervision, task-failure construct, per-step cost and family rather than project split limit transfer. | Thesis: generic online warning is prior work. Experiment: distinguish emitted alarm from attributed step; retain independent condition-loss labels and recovered runs. Product: rollback utility needs separate evaluation. Action: narrow novelty, preserve H1/H2 and cohort; adopt no baseline or labels. | 7/10: conference-listed, inspectable curation and matched controls; label construction and external validity remain concerns. |

### Blocker reduced: Unicode aliases could satisfy a distinct-provider count

The readiness audit already trimmed and case-folded provider names, but did not
apply the compatibility normalization used for reviewer identities. Three
negative tests demonstrated that compatibility-equivalent spellings counted
as two providers and incorrectly cleared that prerequisite in an otherwise
synthetic declaration.

Provider identities now use NFKC, trimming and case folding before deduplication.
Those three regressions pass, as does a positive control with a distinct
canonical identifier. All 73 readiness tests pass.
The real candidate remains no_go with 12 blockers, zero reviewed intents and
zero qualified providers; its plan hash is unchanged.

This closes only a spelling-based overcount. It does not resolve commercial
provider aliases, shared infrastructure, organization independence, receipt
authenticity or actual runtime qualification. Synthetic positive declarations
remain test controls, not experimental evidence. No provider was called.
The readiness module is outside the existing freeze inventory, which remains
unchanged and candidate. Human source/reference review, frozen design decisions
and authorized qualification of two independently verified providers remain gates.


## 2026-12-16 review — traceability input contract and evaluator dependence

Search date: 2026-12-16. Searched requirements smells and LLM-assisted acceptance
criteria, agent process/failure evaluation, telemetry/provenance, and annotation
methods. Existing requirements-generation hits were deduplicated; no unchanged
source is counted as a new reading. The following two sources were absent by
title/DOI/arXiv ID. Read abstracts, methods, results and limitations, including
telemetry transfer/label-quality appendices and judge-panel calibration and
bootstrap assumptions. Product implications below are hypotheses, not validation.

| Reference / year / venue / evidence status | Question; data/sample; method | Main result; limitations/threats | Thesis; experiment; product; concrete action | Credibility (0–10) |
| --- | --- | --- | --- | --- |
| M. Y. B. Shamiullah, [Failing Agents Leave Traces: Telemetry Signatures for Multi-Tier Agent Evaluation](https://aclanthology.org/2026.realm-1.56.pdf), 2026, REALM workshop proceedings, pp. 816–831, DOI [10.18653/2026.realm-1.56](https://doi.org/10.18653/2026.realm-1.56); workshop publication, not a main-track paper. | Can operational traces screen failures? 4,671 traces in five domains; test-, API-, finish()- and human-derived labels; group comparisons, corrected tests, logistic classifiers and five-fold CV. | Operational signals have predictive value, with substantial domain dependence; low-effort failures remain invisible. Label heterogeneity, task difficulty, step caps, retrospective whole-trace/artifact features and judge-flagged sampling limit transfer. OR-gate recall trades against false alarms; cross-domain transfer largely reduces to one token signal. | Thesis: generic telemetry detection is antecedent. Experiment: retain operational B0 and require timestamp-admissible prefixes for both B0/B3; never import final patch size or retrospectively computed full-run totals. Product: calibrate triage cost and FPR on the intended stream. Action: add explicit transfer boundary to protocol; no baseline redefinition or labels imported. | 7: proceedings and inspectable methods/benchmark sources; heterogeneous supervision, observational design and limited transfer reduce direct applicability. |
| Guneet Kohli, [Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels](https://arxiv.org/html/2605.29800v1), 2026, arXiv:2605.29800v1, DOI [10.48550/arXiv.2605.29800](https://doi.org/10.48550/arXiv.2605.29800); preprint, no peer-reviewed venue verified. | Does model diversity imply evaluator independence? Nine judges/seven families; 1,000 entropy-stratified items from each of three ChaosNLI datasets with 100 human labels/item, plus RewardBench robustness; error correlations, Kish/eigenvalue effective counts, conditional voting simulations and permutation/bootstrap analyses. | Correlated errors sharply reduce nominal panel independence. Limits: classification/preference constructs, majority-label validity, fixed panel/model snapshot, exchangeability assumptions and item rather than project uncertainty. | Thesis: agreement is not independent validity. Experiment: model votes cannot replace independently blinded human annotation or be counted as extra independent observations. Product: consensus needs separate calibration and escalation evaluation. Action: preserve human label gate and project-cluster inference; adopt no Kish estimator or automated adjudication. | 6: detailed inspectable methods and public input benchmarks, but preprint status, majority-label construct and domain/panel limits constrain transfer. |

### Blocker reduced: malformed constraint lineage digests admitted at checkpoints

Before: the checkpoint contract accepted any 64-character digest and coerced
non-string values, including a 64-digit integer, into an apparent hash. The
downstream deployable feature extractor does not validate these digest bytes.
Five new regression cases reproduced acceptance of malformed values.

Action: require a string and 64 lowercase ASCII hexadecimal characters after
the existing outer-whitespace normalization. Add 13 public-entry-point cases:
11 invalid inputs, a genuine SHA-256 positive control and a legacy whitespace
compatibility control. The affected checkpoint, staged-runtime, atomic-obligation
and freeze suites pass 60 tests. Refresh only agents/checkpoints.py in the
candidate freeze inventory; preserve all other hashes and candidate status.

After: malformed digest encodings fail at ingestion. This is syntactic
traceability hardening, not proof that a well-formed digest matches a real
requirement, that a provider is authentic, or that a label is correct. Real
readiness remains no_go with 12 blockers, zero reviewed intents and zero
qualified providers; the 144-episode engineering plan remains non-confirmatory.
Next human dependency: independent source/rubric review, frozen collection
decisions and specifically authorized authentic two-provider qualification.
No provider calls, collection authority, real labels or private Drive content
were introduced.


## 2026-12-23 review — context-event cutoff and harness-evidence boundaries

Search date: 2026-12-23. Searched requirements smells/downstream generation,
acceptance-criteria validation, agent process evaluation and failure attribution,
provenance/context handling, and evaluation methods. Compared titles, DOI and
arXiv IDs with this matrix. The acceptance-validation prototype was already
assessed and is not counted again. PROFES's official program now confirms the
previously screened requirement-smells paper in its research-paper track
(2 December); no new final-paper result or effect estimate is inferred from
that program abstract. The new full-text assessment is below.

| Reference / year / venue / evidence status | Question; data/sample; method | Main result; limitations/threats | Thesis; experiment; product; concrete action | Credibility (0–10) |
| --- | --- | --- | --- | --- |
| TraceLite AI (Cao et al. in arXiv metadata), [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](https://arxiv.org/pdf/2610.32285v1), 2026, arXiv:2610.32285v1, 23 October; preprint, no peer-reviewed venue verified. | How can harness obligations be evaluated separately from task success? 95 targeted tasks, four harnesses, nine model configurations, 3,420 selected executions; native-trace normalization, criterion-specific evidence selectors, deterministic checks, semantic judging and predeclared candidate links. Read abstract, boundary/admission/scoring methods, selected-run protocol, results and PDF Sections 5.7/6.1; HTML conversion truncates after Section 5.3. | Task success and harness-criterion satisfaction diverge. One selected execution per cell includes recovery replacements; no within-cell repeatability estimate. Task/configuration/judge budgets vary; coverage is uneven. Not-exercised semantic harness criteria are resolved using terminal Agent outcomes, so layers are not independent. Missing selector evidence is scored as unsupported, not a confirmed defect. Candidate-link precision and judge agreement are not established. | Thesis: harness evidence is an antecedent, not condition-loss/H2 validation. Experiment: keep apparatus admission, temporal admissibility and blinded scientific labels separate; never use outcome-conditioned harness scores as T1–T3 features. Product: evidence-linked diagnosis is an adjacent workflow, with causal and usability claims still untested here. Action: explicit protocol boundary and offline cutoff regression; import no corpus, labels, score or attribution taxonomy. | 6: inspectable benchmark contracts, public code/data links and explicit evidence boundaries; preprint, selected rather than repeated cells, semantic-judge dependence and unvalidated attribution constrain credibility and transfer. |

Official venue update retained separately from effect claims:
[Villamizar et al., PROFES 2026 research-paper program](https://conf.researchr.org/details/profes-2026/profes-2026-Research-Papers/22/On-the-Impact-of-Requirement-Smells-in-LLM-Based-Code-Generation).
This updates venue metadata only; the existing full-text assessment remains
the source of method/result limitations.

### Blocker reduced: context events could cross the pre-final boundary

Before: context events had internally valid, timezone-aware timestamps, but the
checkpoint validator accepted terminal stage names and events ending after the
enclosing T3 tool completion. A supplied episode-start boundary was not applied
to nested context events. Eight failing regression cases reproduced admission
of these inconsistent records; this is not evidence of historical collected
leakage.

Action: allow only T1/T2/T3 context stages in pre-final checkpoint payloads.
When validating the complete AgentExecution, require each normalized context
event to end no later than its enclosing tool.completed timestamp and, when
not_before is supplied, to start no earlier than that episode boundary.
Comparisons use timezone-aware instants and inclusive bounds. Do not infer a
lower boundary from the first provider call: legitimate context preparation
starts before that call.

Verification: 13 new cases cover eight rejections and five positive controls
(inclusive bounds, timezone equivalence, unchanged inputs and absent legacy
events). The affected context/checkpoint, staged-runtime, atomic-obligation
and candidate-freeze suites pass 76 tests. Only agents/checkpoints.py changes
in the freeze inventory; status remains candidate.

After: these demonstrably out-of-window/terminal-stage records fail admission.
This checks supplied clocks and stage metadata, not clock authenticity, complete
capture, per-stage context causality or the absence of semantic leakage hidden
inside otherwise admissible fields. Rejected evidence must not become a
condition-loss label. Genuine collector qualification remains a human-reviewed
gate. The real engineering candidate still returns no_go with 12 blockers,
zero reviewed intents and zero qualified providers; no provider was called.
Next dependency: authentic runtime/collector qualification after independent
source/rubric review and explicit bounded runtime authorization.


## 2026-12-30 review — ambiguous provider JSON and annotation validity

Search date: 2026-12-30. Searched requirements smells/downstream generation,
acceptance-criteria validation, agent/provenance evaluation and annotation
reliability. Existing PROFES and requirements-generation hits were deduplicated.
The following DOI/title was not yet present. Read the published abstract,
methodology (datasets, prompt selection/ensemble, label extraction, precision),
results, deployment recommendations and limitations; inspected Table 25's
accuracy/coverage denominators. This is a new reading, not a newly published
December paper.

| Reference / year / venue / evidence status | Question; data/sample; method | Result; limitations/threats | Thesis; experiment; product; concrete action | Credibility (0–10) |
| --- | --- | --- | --- | --- |
| Hossain, Karip, Kabir, Shatabda and Islam, [Systematic Failure Analysis of Open-Weight LLM Annotators for Classification Tasks: Taxonomy, Uncertainty Signals, and Deployment Boundaries](https://aclanthology.org/2026.emnlp-main.2037.pdf), 2026, EMNLP main proceedings, DOI [10.18653/2026.emnlp-main.2037](https://doi.org/10.18653/2026.emnlp-main.2037); peer-reviewed conference paper. | When do accessible LLM annotators fail? 14 instruction-tuned 7–11B models, five base/instruct pairs, 51,189 instances across ten labeled classification datasets; fixed FP16, three prompt types with three samples each, hierarchical voting, label-space log-probabilities and error/calibration diagnostics. | Unanimity can improve selective accuracy but worsens it under shared bias; syntactically valid labels can remain wrong. Closed-label tasks, label wording, prompt-format confounding, model/precision scope and dataset weighting constrain transfer. Accuracy includes invalid outputs while macro-F1 uses valid-only outputs; denominators differ. | Thesis: no evidence of temporal condition-loss detection. Experiment: preserve independent human labels, frozen prompts, invalid-output accounting and explicit metric populations; do not auto-accept consensus labels or import routing cutoffs. Product: uncertainty-based escalation is a separately evaluable hypothesis. Action: add the protocol boundary and record the ECE tension below; no label taxonomy, estimator, cutoff or provider change. | 7: main-track review, broad public benchmark inputs and inspectable prompt/metric details; scope limits and the deployment/calibration tension reduce direct transfer and replication confidence. |

### Tension retained for human methodological review

Section 5.1 recommends ECE screening on an unlabeled probe set while describing
a ground-truth-free pipeline. This review's methodological concern is that
conventional ECE needs empirical correctness against reference labels; predicted
confidence alone does not supply it. The paper's measured benchmark ECE values
do not establish unlabeled deployment calibration. Do not adopt its ECE/LBI
thresholds, task-specific P75 acceptance rule or human-workload claims for the
thesis. A future auxiliary annotator/product study would require independently
labeled development/calibration data and a separately evaluated coverage/risk
policy. This does not silently resolve the authors' deployment claim.

### Blocker reduced: provider response decoding could erase evidence

Before: agents/staged_runtime.py parsed T1, T2 and terminal responses using
last-member-wins JSON decoding. Duplicate constraint, check or criterion names
could silently replace supplied values before schema or substantive validation.
This is separate from the previously hardened annotation-input loader.

Action: reject decoded duplicate object members at every nesting depth using
an object-pairs hook, including escaped-equivalent names and repeated identical
values. Preserve existing unambiguous JSON/fenced/prose wrappers and repeated
field names in separate objects. The error message exposes no response content.

Verification: 11 regression cases fail on the old decoder (eight parser cases
and three complete staged executions). Fifteen new cases cover rejection,
valid controls and recovery through the existing explicitly configured retry
policy. With the default one-attempt policy, an invalid response stops before
requesting a later stage; an invalid terminal response returns no execution.
Earlier emitted T1/T2/T3 checkpoints are not erased when T4 fails.
All 92 affected runtime/context/atomic-obligation/checkpoint/freeze tests pass.
Only agents/staged_runtime.py changes in the candidate freeze inventory.

After: this source of silent decoder-side replacement is rejected. It does not
prove semantic correctness, detect duplication already lost upstream, or audit
all response extraction ambiguities or retry-cost capture. An admissibility/
format failure is not automatically a scientific condition-loss label. Runtime
qualification must inspect the whole capture path and predeclared attempt/
missingness policy. Real readiness remains no_go: 12 blockers, zero reviewed
intents, zero qualified providers, unchanged 144-episode engineering plan.
Human corpus/rubric review, authentic two-provider qualification and bounded
runtime authorization remain dependencies. No real provider was called and
no private Drive content, approvals or scientific labels were published.
