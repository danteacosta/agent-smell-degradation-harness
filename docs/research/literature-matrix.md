# Literature matrix

Last updated: 2027-01-02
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
| *Automata from Agent Traces: Failure and Next-Step Prediction*, arXiv 2608.23670v1, 2026, **preprint**; [arXiv](https://arxiv.org/abs/2608.23670) | Can finite-state machines extracted from agent traces predict failure and next steps? 12 public benchmarks over 8 domains; 2,000 SWE-agent traces; deterministic prefix-tree/right-congruence construction; gradient-boosted failure classifier; prefix monitor. | Full-trace failure AUROC 0.799 on SWE-agent (up to 0.941 on tau2-bench telecom) differs from prefix-monitor rank-AUROC 0.66 near 25% completion. Retrospective trace replay simulates stopping near 32%; it does not establish a live intervention benefit. High failure prevalence makes F1 alone misleading. Splits are random 80/20 by trace with no task/repo stratification reported; the activity-extraction function is dataset-specific; no requirement or task semantics. | Thesis/experiment: shows that a semantics-free process-structure monitor can already rank failing runs before the end, so B0 (static + operational) must not be assumed weak; any B3 gain has to be shown over a strong structure-only operational feature set, with project-level splits (their trace-level split does not establish unseen-project generalization and risks shared-project regularities). Product: a cheap generic trace monitor is the obvious alternative to explaining *which* requirement condition was lost. Action: add a "structure-only trace monitor" as an optional operational ablation (see `temporal-warning-protocol.md`); no change to B0/B3 definitions. | 5/10: transparent method and many datasets, but preprint, trace-level split, outcome = task failure rather than constraint loss. |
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
validity of the PDF. The 2026-10-06 web search also surfaced AgentForesight (ICML 2026,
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

## 2026-10-29 entry: generation coupling in test pipelines (Konstantinou et al.) and prefix-monitor limits

Search and reading date: 2026-10-29. Read: arXiv abstract page and HTML rendering of 2607.05139v1 (benchmarks, models,
workflow definitions, metrics, tests, threats); abstract pages only for 2609.02057 and 2608.29685 (method details and
numbers beyond the abstracts were not inspected, so both are context, not citable results). All three are 2026 sources
that were not in this matrix. Related searches otherwise returned sources already recorded (2609.29208, 2604.21505,
2607.00711, 2608.03222, 2605.08715).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Konstantinou, Tambon and Papadakis, [*On the risk of coding before testing: An empirical study on LLM-based test generation workflow*](https://arxiv.org/abs/2607.05139), arXiv preprint v1, 2026; no peer-reviewed venue listed | Does faulty generated code bias the tests generated after it? HumanEval+ (164), MBPP (974), BigCodeBench (1,140); five LLMs; for each task one naturally faulty implementation (10 samples at T=0.8, fewest failing reference tests kept). "Independent" = tests from a fresh session with only the task description; "coupled" = same conversation with the faulty code in context. Fault detection = test fails on faulty code and passes on reference. | Abstract: about 14% detection when coupled vs about 25% independent; body: 7.9-17.7 points per model, Mann-Whitney p<0.05 for all five models. Unclear in the page whether body gains are relative or absolute. Faults are naturally occurring code bugs, not omitted requirement conditions; function-level benchmarks; five models; task-level (not project-level) clustering; preprint. | Thesis: independent corroboration, in a different setting (code to tests), of the QP4 premise that artifacts sharing a corrupted upstream source lose independent detection power. It does not test requirement omission and must not be cited as support for the exploratory coupling result in section 13. Experiment: supports keeping the code-blind, requirement-sourced tester arm and reporting the coupled vs independent contrast as its own estimand; adds a threat to validity: any tester session that sees the generated implementation is coupled. Product: supports generating review tests from the requirement, not from the diff. Action: cite as context in the QP4 related-work paragraph; record in the protocol that tester prompts must not contain generated code; no change to H1/H2. | 6/10 (transparent design, five models, tests reported; preprint, function-level, abstract and body disagree on effect framing) |
| Pan, Shen, Lu, Ding, Cheng and Wang, [*Monitoring Web Agents Without Internal Signals*](https://arxiv.org/abs/2609.02057), arXiv preprint v1, 2026; abstract only | Prefix-level risk prediction for web agents from observable trajectory signals; WebArena-Lite and Online Mind2Web, five backbones; macro and micro features, key-step labels (first uncorrected critical error) instead of inheriting the final outcome. | Abstract claims competitiveness with internal-signal baselines, early intervention under fixed false-cut budgets and transfer across held-out website categories. No numbers or limitations were read. | Thesis: context for H2 prefix-monitor literature; web agents, not requirement preservation. Experiment: key-step labelling is a possible label-plane contrast to final-outcome labels; held-out category split parallels project-level holdout. Action: none until the full text is read; do not score. | unscored (abstract only) |
| Li, Yu, Zang, Zhuang, Mo and Gan, [*Last Step Matters: Early Uncertainty Cannot Predict Failure in Long-Horizon Agents*](https://arxiv.org/abs/2608.29685), EMNLP 2026 main conference (per arXiv listing), abstract only | Can verbal confidence or perplexity flag agent failure early? Deep-research tasks. | Reported mean AUROC 0.85 at completion but no signal above 0.60 at 50% progress, attributed to path switching. Sample, models and method were not read; deep-research domain. | Thesis: a peer-reviewed caution that generic uncertainty features are weak early predictors, which supports keeping B0 a strong operational baseline and treating a negative H2 as informative. Not evidence about requirement-condition provenance. Action: re-read the full text before citing numbers; no change to H2. | unscored (abstract only; venue acceptance per arXiv comment) |

Human decision flagged: whether the QP4 related-work text may cite 2607.05139 as corroborating context (this entry
recommends context only). The tester-prompt rule above is a protocol-hygiene recommendation, not yet adopted.

## 2026-10-30 entry: requirement-derived test adequacy (Req2Test-Bench) and confirmatory self-testing in verifier generation (VerifierBench)

Search and reading date: 2026-10-30. Read: arXiv abstract page and HTML rendering of 2610.36584v1 (benchmark construction,
metrics, results, failure analysis, limitations); HTML rendering of 2610.28679v1 up to character 100,000 of 159,667 (the
final 59,667 characters were not read). 2607.13918 (partially correlated verifier cascades) returned only an unreadable PDF
and is listed as pending, unscored. Neither scored source was in this matrix. Related searches otherwise returned sources
already recorded (2604.21505, 2607.00711) or adjacent surveys not read in full (2606.06563, 2604.24703).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Qi, Liu, Lin, Zhou, Sun and Dong, [*Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements*](https://arxiv.org/abs/2610.36584) (Req2Test-Bench), arXiv preprint v1, submitted 2026-10-27; no peer-reviewed venue listed | Can coding agents write tests that validate required behavior when the implementation is withheld? 5,086 execution-validated instances from developer-written Gherkin/BDD artifacts in 8 open-source projects, 5 languages, 4 BDD frameworks; 2,051 instances (780 Features) evaluated in the paper; 8 agent-model-reasoning configurations. Primary metric KillComplete@1: the test passes and kills every mutant the developer-written reference test kills. | Best Pass@1 82.8% but KillComplete@1 33.8% (CI 28.4-38.1); the highest KillComplete@1 in the table is 35.9% (Claude Code/Sonnet), not the configuration named best in the abstract. Of 200 sampled kill-incomplete tests, 90-99% were attributed to an information gap (ambiguous setup >50%, tacit expected outcome up to 28%, hedging ~10%). Hiding all implementation bodies cut Pass@1 2.5-9.1 points but KillComplete@1 only 0.1-3.7. Best of three generations +8.6-10.2 points; repeated runs flipped up to 24% of pass verdicts. Limits: one developer test as adequacy reference; artificial mutants; purposive 8 projects; public projects possibly in training data; Gherkin is more structured than informal requirements; failure categories coded on a 400-item sample by the authors. | Thesis: strong context that "tests pass" is a weak proxy for requirement coverage and that missing information in the requirement limits requirement-derived tests; it does not test deliberate omission of one condition, nor a coupled vs code-blind contrast, so it is not support for the section 13 coupling result. Experiment: (a) report oracle/tester adequacy as kill-completeness-style coverage of the target condition, not pass rate alone; (b) stochastic repetition of tester generation is needed (verdict flips up to 24%), which supports the existing repeated-run rule; (c) possible training-data exposure of public projects is a shared threat already tracked as contamination. Product: confirms that requirement-grounded test generation is crowded prior art; the differentiator remains auditing whether an existing verifier lost an obligation. Action: cite as context in the QP4 related-work paragraph and in the oracle-qualification threat; no change to H1/H2, B0/B3 or frozen materials. | 6/10 (large, execution-validated, multiple agents, failure analysis; preprint, single reference test, abstract and table disagree on the best configuration) |
| Yin, Chen, Wang, Sun, Song, Jin and Zhang, [*VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents*](https://arxiv.org/abs/2610.28679), arXiv preprint v1, submitted 2026-10-19; no peer-reviewed venue listed; read up to character 100,000 of 159,667 | Can an agent write an executable PASS/FAIL verifier from the same instruction and environment it solves? 222 tasks from six agent benchmarks, 4,993 hidden test cases (1,566 positive, 3,427 negative) screened by six checks (replay, repeatability, provenance, input-label consistency, trivial baselines, mutation); 19 models in a common harness plus 17 native/third-party harness configurations. | Normalized balanced accuracy 10.6-62.1; true-positive rates 21.1-70.2% vs true-negative rates 79.2-96.3%, so verifiers reject invalid solutions more reliably than they accept valid ones; all-reject verifiers account for 87.9-96.0% of false rejections in archived records. Authors identify "confirmatory self-testing": generation-time self-tests only exercise solutions the verifier already allows. Limits stated: agreement with retained reference verifiers is not semantic correctness; point estimates without repeated generations or significance tests; mechanisms found by reading hand-selected verifiers, not by intervention; remedies not evaluated; final 37% of the text not read here. | Thesis: context for the claim that a verifier built from the same specification as the artifact it checks inherits that specification's gaps; it concerns agent-task verifiers, not requirement omission. Experiment: motivates qualifying the tester/oracle on permitted variations (the B arm already does this for requirement text) and reporting acceptance as well as rejection rates, since a tester that rejects everything inflates "detected loss". Product: the false-reject mode is a design constraint for any review-test product: report precision of alarms against known-valid variants. Action: add an acceptance-of-valid-variant (specificity) check to oracle qualification as a proposal for human decision; cite as context only. | 5/10 (large, systematically screened, authors state limits; preprint, point estimates, partially read, mechanism evidence is anecdotal) |

Pending full-text reading, outside the canonical matrix (no credibility score; not citable as results): Han, *Partially Correlated
Verifier Cascades in LLM Harnesses* (arXiv 2607.13918, preprint) - PDF text was not extractable on 2026-10-30; and *Engineering
Reliable Commit Gates for Agentic AI* (arXiv 2609.10969, preprint) and *Correlated Errors in Large Language Models*
(arXiv 2506.07962) - surfaced by search, abstracts not read.

Human decisions flagged: (1) whether QP4 related work may cite 2610.36584 and 2610.28679 as context (this entry recommends
context only, and not as support for any exploratory coupling number); (2) whether oracle qualification should add a
specificity check on valid variants of the target condition (a design change, not adopted).

## 2026-10-31 entry: pending trajectory sources read (Majgaonkar et al. on success/failure trajectories; TrajMark)

Search and reading date: 2026-10-31. Both sources were previously listed as abstract-only/pending and unscored. Read: arXiv HTML
rendering of 2511.00197v1 (research questions, data, per-agent step counts, localisation results, threats) and of 2609.10416v1
up to character 100,000 of 209,762 (problem, setting, method, headline results and stated limitations; the remaining 109,762
characters, including appendices and attack details, were not read). No new sources were found in this pass; the point is to
close two pending readings. The two earlier pending rows (2026-10-22 and 2026-10-24 sections) are superseded by this entry.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Majgaonkar, Fei, Li, Sarro and Ye, [*Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories*](https://arxiv.org/abs/2511.00197), arXiv preprint v1 (2025-10-31), header names ICSE 2026 as target conference; peer-review status not verified | Do successful and failed agent trajectories differ in length and localisation? Trajectories of OpenHands (CodeAct 2.1/Sonnet), SWE-agent (Claude 4 Sonnet) and Prometheus (GPT-4o on Lite, Devstral on Verified) on SWE-Bench Lite and Verified; RQ1 qualitative on 9 trajectories, RQ2 step counts, RQ3 file/function/hunk localisation against the gold patch. | Mean steps are higher in failures in every agent/benchmark cell (e.g. OpenHands Verified 54.1 vs 98.6; Prometheus Lite 87.2 vs 136.5; SWE-agent 158.4 vs 178.3), with larger failure variance. Successful patches hit the gold file >90% of the time but the gold function only about 21-34%; failed patches still hit the gold file 59-81%. Threats: qualitative sample of 9 trajectories, no total trajectory count stated, step extraction across three log formats may be inconsistent, gold-patch matching is only a guide, no task-difficulty control, descriptive rather than predictive. | Thesis: context only; it says nothing about requirement conditions. Experiment: supports keeping `operational__event_count`/length in B0 as a baseline that H2 must beat, because length alone already separates outcomes descriptively (task difficulty is a likely common cause); report B3 gain conditional on length. File-level localisation is a poor proxy for condition-level correctness, consistent with scoring per `constraint_id` instead. Product: failure runs are longer and more variable, so a length alarm is a cheap competitor to any provenance monitor. Action: no protocol change; cite only as descriptive context for the length confound, never as a predictor result. | 5/10: ICSE-targeted preprint with transparent per-agent tables, but small qualitative core, no difficulty control and no predictive evaluation |
| Zeng et al., [*TrajMark: Ownership Attribution and Segment-Level Tamper Localization for Coding-Agent Trajectories*](https://arxiv.org/abs/2609.10416), arXiv preprint v1 (2026-09-09), cs.CR; no peer-reviewed venue listed; read up to character 100,000 of 209,762 | Can a released coding-agent trajectory be attributed to an owner and have local edits localised? Training-free symmetric-key scheme: a 6-bit owner ID encoded by rewriting selected READ actions, plus read-only keyed integrity seals at segment boundaries and a terminal seal. SWE-agent, OpenHands and OpenDev; DeepSeek V4 Flash, GPT-5 mini, MiniMax M3; 50-instance lists from SWE-bench Python and SWE-PolyBench Java/JavaScript; seeds 42/45/48. | Reports exact owner recovery on clean batches, 95.5-100% detection of exhaustive eligible single-site edits across nine agent-LLM conditions, 95.8% of random single-action corruptions localised to an accepted region (not the individual action), and matched Pass@1 of 26.9% with vs 26.3% without watermarking. Limits stated by the authors: symmetric key only (no public verifiability or non-repudiation), no freshness or binding to task/commit/patch, adaptive and compound attacks out of scope, formal bound only for one-shot single-segment substitution, deleted content cannot be reconstructed, baselines are reimplemented adaptations. Utility overhead measured only through Pass@1. | Thesis: adjacent to trace integrity, not to requirement-condition loss; it does not support or change H1/H2. Experiment: it exposes a design risk, not a result. Sealing adds m + floor(m/2) + 1 actions and rewrites READ actions, so a sealed or watermarked trajectory would change `operational__event_count` and action-type features. Any integrity or ownership layer must therefore be applied after feature extraction or its inserted actions excluded from the deployable feature plane, otherwise B0 and B3 differ for a reason unrelated to provenance. Product: integrity sealing is a possible later audit feature, separate from the scientific line. Action: no protocol change; keep as a design note. | 4/10: preprint in an adjacent security area, headline results from the authors' own settings, real limitations disclosed, only about half the text read |

Human decisions flagged: (1) whether the pre-registration should state that trajectory length/event count is retained in B0 and
that the B3 gain is reported conditional on it (already consistent with the B3 = B0 + provenance invariant; this entry only
supplies descriptive support); (2) none for TrajMark: it stays context, and any future trace-sealing feature needs an explicit
exclusion rule for inserted actions.

## 2026-11-01 entry: LLM support in human requirements inspection (Broccia et al.) and a deduplication check

Search and reading date: 2026-11-01. Searches covered requirement omission/underspecification, requirement smells with
downstream impact, and trajectory early warning. Every other hit was already in this matrix (2609.29208, 2607.09510,
2605.26563, 2607.01953, 2603.26233) or is the ICSE-NIER paper of Vogelsang et al. (arXiv 2501.04810), which is scored
above under its DOI; it is not re-scored. One new source was read: the arXiv HTML rendering of 2608.21298v1 in full text
(research questions, design, analysis, effect reporting, threats). 2608.16411 (risk-free agent deployment) surfaced by
search and was not read; it is pending and unscored.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Broccia, Frattini, Arora, ter Beek, Fantechi, Vogelsang and Ferrari, [*Human-AI Collaboration in Requirements Engineering: Evidence of the Negative Effect of LLMs on Requirements Inspection*](https://arxiv.org/abs/2608.21298), arXiv preprint v1, submitted 2026-08-21; no peer-reviewed venue listed | Does ChatGPT support change time, smell-detection accuracy and nocuous-smell classification in requirements inspection? Crossover with 34 BSc students, two game requirement documents (Arkanoid 40 requirements/21 smells; Snake 39/19), nine smell types, at most one smell per requirement; Bayesian regression per outcome | Reports lower smell-detection F1 with LLM support (about 8 points) and no clear effect on duration or classification. The text itself says the credible intervals overlap, and the learning-effect figures differ between Section 4.2 and the RQ summary, so the headline "negative effect" is stronger than the text supports. Ground truth by author consensus without agreement statistics; novice students; simplified documents; ChatGPT model not fixed | Context only. It concerns human inspectors, not agent trajectories or loss of testable conditions. Descriptive support for not assuming that an LLM-assisted smell label is more reliable than an unassisted one: any LLM-assisted pre-annotation of smells in the label plane should be reported as such and kept out of blind adjudication. No change to H1/H2, B0/B3 or frozen materials. Product: no direct evidence for or against LLM triage assistants for professionals | 4/10 |

Human decision flagged: whether the annotation protocol should state that LLM-generated smell suggestions are not shown to
blind annotators (a protocol rule, not adopted by this entry).

## 2026-11-02 entry: Gherkin from regulations and goal-drift probes (adjacent context only)

Search and reading date: 2026-11-02. Searches covered requirement smells with acceptance-criteria generation, and
specification-loss / provenance / early-warning for agents. Every other hit was already in this matrix (2607.01980,
2606.25550, 2608.21298, 2607.01236, 2605.27690, 2501.04810). Two sources were read at abstract/summary level through a
summarising fetch tool (arXiv abstract page; ICML virtual page); neither full text was inspected, so figures must be
re-checked before being quoted. No code or protocol change follows from either; both are recorded to avoid rediscovery.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Hassani, Sabetzadeh and Amyot, [*From Law to Gherkin*](https://arxiv.org/abs/2508.20744), arXiv preprint v2 (2026-03-11), reported as accepted in *Information and Software Technology*; acceptance not verified against the venue | Can LLMs derive Gherkin scenarios from food-safety regulations? 10 participants rated 60 specifications (Claude, Llama), 120 assessments, five criteria | Ratings concentrated in the top two categories (e.g., clarity 100%, completeness 94.2%); no reliable difference across raters or models; qualitative notes still report omissions, hallucinations and mixed intents. One domain; rating scale not defined in the abstract; high perceived quality coexists with reported omissions | Thesis: supports treating perceived quality of generated criteria as insufficient evidence of retained conditions, consistent with measuring loss per constraint_id rather than by rater impression. Experiment: none. Product: reviewers over-trust fluent criteria, motivating a diagnosis of what was lost. Action: context only; do not cite as evidence of LLM acceptance-criteria quality | 5 |
| Chen, [*Goal-Drift Probes: Anticipating Multi-Turn LLM Agent Failure From Mid-Network Activations*](https://icml.cc/virtual/2026/67962), ICML 2026 workshop poster (Agents in the Wild); workshop-level review | Can goal drift be detected from residual-stream activations before the failing action? ALFWorld, Qwen2.5-7B-Instruct ReAct (replication Llama-3-8B), about 970 pooled valid_seen trajectories; linear probes, step-index residualization, held-out task types and collections | Reports AUC 0.99 three steps ahead, at least 0.939 after linear step-index residualization, 0.88-0.91 on held-out collections. Single benchmark, 7-8B open models, offline probes, residualization only linear, no limitations section on the page | Thesis: model-internal early warning; H2 uses only T1-T3 external provenance, so this is a different observable and not a baseline. Experiment: reinforces keeping step/length controls in B0 and held-out collections as the generalisation test. Product: needs white-box access, unlike trace-level monitoring. Action: context; no baseline added (activations unavailable for provider-backed runs) | 4 |

Human decision flagged: none. Neither source changes a hypothesis, metric or protocol rule.

## 2026-11-03 entry: process-centric trajectory graphs with online intervention (Graphectory) and contract supervision (ContrAgent)

Search and reading date: 2026-11-03. Searches covered requirement omission in LLM code generation and trajectory early
warning/provenance for software-engineering agents. Already in this matrix and not re-scored: 2609.29208 (requirement
smells in code generation), 2507.20439 and 2610.12375. Two sources were read. Graphectory: the arXiv HTML rendering of
v2 up to about character 100,000 of 126,000 (research questions, data, method, main results, stated limitations); the
tail of the monitor evaluation (Section 3.5) was not read, so the intervention figures below come from the visible text
and must be re-checked before being quoted. ContrAgent: abstract page only. 2605.17169 (position paper on explicit
provenance) surfaced and was not read; it is pending and unscored.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Liu, Chen, Krishna, Sinha, Ganhotra and Jabbarvand, [*Process-Centric Analysis of Agentic Software Systems*](https://doi.org/10.1145/3798271) (arXiv 2512.02393), *PACMPL* 10 (OOPSLA1), 2026, peer-reviewed | How do SWE agents behave as processes, and can online process monitoring reduce trajectory problems? SWE-agent and OpenHands with four LLMs (eight agent-model pairs), 500 SWE-bench Verified issues, about 4,000 trajectories, Pass@1. Graphectory: cyclic graph of agent actions with temporal and structural edges, phases Localization/Patching/Validation, six graph metrics; an online monitor flags plan violations and loops and intervenes | Unresolved runs show larger graphs and more back edges; metrics rise with human-rated difficulty; resolved runs usually end in Validation. The visible text reports resolution gains of 6.9-23.5% on problematic instances with monitor intervention and under 10 ms overhead. Limits stated: two agent frameworks, phase labels need human judgment (GPT-5 as third annotator), single Pass@1 runs, early terminations for one model. It evaluates repair of process pathologies, not prediction of requirement loss, and graph size is confounded with task difficulty | Context for H2 only: process structure is observable and differs between failed and resolved runs, which supports reporting trajectory length/size features inside B0 (consistent with the TraceProbe and Majgaonkar entries). It does not show that T1-T3 provenance detects omitted conditions. Design implication, not adopted: an intervening monitor changes the trajectory it measures, so confirmatory episodes should be recorded without monitor intervention. Product: closest peer for "monitor traces"; the differentiator remains explaining which requirement obligation was lost, not that the run looped. Action: record a protocol note (below) | 7 |
| Xiao and Nuzzo, [*Symbolic Temporal Supervision of LLM Agents Using Contracts*](https://arxiv.org/abs/2609.18128) (ContrAgent), arXiv preprint v1, 2026-09-16; no peer-reviewed venue listed | Can assume-guarantee contracts in LTLf, compiled to DFAs over tool-call traces, gate agent actions online and audit traces offline? Four benchmarks (not named in the abstract) | Abstract reports verdicts matching LLM-judge and rule-based guardrail baselines with deterministic outputs and much lower per-call latency; no numbers, limitations or benchmark names were read | Adjacent context only. Contracts are specified over tool-call predicates, not over natural-language requirement obligations, so they do not address the omitted-condition problem. Useful vocabulary for the ARP gate/contract layer and a possible deterministic baseline family for B0; no change adopted. Action: read the full text before any citation beyond "related monitoring work" | 4 |

Human decision flagged: whether the confirmatory protocol should state that T1-T4 episodes are recorded without any
online intervention or rollback (a protocol rule, not adopted by this entry), and whether Graphectory-style graph metrics
belong in the B0 feature set (a design choice that also affects the B3-minus-B0 contrast).

## 2026-11-04 entry: explicit provenance position paper (closes pending 2605.17169) and trajectory fingerprints (ProcGrep)

Search and reading date: 2026-11-04. Searches covered requirement omission in LLM code generation and trajectory early
warning/provenance for software-engineering agents. Already in this matrix and not re-scored: 2607.18886 (TraceDev),
2607.00711, 2604.21505, 2507.20439, 2604.11641 (CodeTracer) and 2605.27690. Both sources below were read at abstract-page
level only (no method, data or limitation sections); every figure comes from the arXiv abstract and must be re-checked in
the full text before being quoted. AgentGuard (Microsoft Research blog) surfaced as vendor material and is not scored.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Hu, Huang, He, Sun, Dong and Huang, [*Responsible Agentic AI Requires Explicit Provenance*](https://arxiv.org/abs/2605.17169), arXiv preprint v1, 2026-05-16, marked under review; no venue | Why must agentic systems carry explicit provenance, what must it encode, and how can it be computed across lifecycle layers? Position paper: causal attribution function, "responsibility tensor", four-layer lifecycle architecture, one worked incident | Abstract mentions "preliminary experiments" that provenance can be estimated and intervened on online; no setup, scale or results visible. Evidence is conceptual plus one illustrative incident. Provenance here serves responsibility assignment, not detection of lost requirement conditions | Thesis: vocabulary support for provenance as a prerequisite, not evidence for H2 (which tests whether T1-T3 provenance carries predictive signal beyond B0). Experiment: none. Product: positions "responsibility" framing of audit trails; the lost-obligation explanation remains the differentiator. Action: context only; do not cite as support for detection | 3 |
| Oderinwale, [*Agent trajectories as programs: fingerprinting and programming coding-agent behavior*](https://arxiv.org/abs/2606.16988), arXiv preprint v2, 2026-11-02 (v1 2026-06-15), cs.SE; no peer-reviewed venue listed | Can coding-agent behaviour be compared procedurally across models? Ten agents on SWE-bench trajectories; induced procedural vocabulary, probe over procedural signatures, Jensen-Shannon divergence; releases ProcGrep (open source) | Abstract reports 85.7% correct attribution of unseen trajectories to the producing agent, and lower divergence between a distilled student and its teacher (0.25, about half other pairs). Single author, abstract-only reading, no limitations visible | Experiment: procedural features identify the producing model, so a pooled B0 or B3 classifier can learn provider identity instead of requirement loss. Supports (as a descriptive caution, not proof) reporting B3 minus B0 with provider as a grouping or stratifying factor and checking leave-one-provider-out where two providers exist. Product: ProcGrep is an open-source trace-audit alternative to review. Action: threat-to-validity note below; no metric changed | 4 |

Threat to validity recorded (not a protocol change): with two providers, procedural trajectory features may encode which
model produced the run. A pooled B3-versus-B0 contrast could then reflect provider identity if provider and defect
status are unbalanced across projects. The existing project-level split already prevents project leakage; provider
balance within the clean/defective pairs and provider-stratified reporting are the controls to confirm.

Human decision flagged: whether the pre-registration should state provider-stratified (or leave-one-provider-out)
reporting of the B3 gain, and whether to read the full text of 2606.16988 before citing it.

## 2026-11-05 entry: strained-coherence pre-failure signal (adjacent context) and provider-balance diagnostic

Search and reading date: 2026-11-05. Searches covered requirement omission in LLM code generation and coding-agent
trajectory early warning/provenance. Already in this matrix and not re-scored: 2607.09510, 2604.11641, 2505.13360 and
2507.20439. One new source was read at arXiv abstract-page level through a summarising fetch tool; the full text was not
inspected, so every figure must be re-checked before being quoted. 2507.07548 (developer-practice interviews, 2025) surfaced
and was not read; it is pending and unscored.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Pandya, Zhang and Lyu, [*Strained Coherence: A Pre-Failure Signal in Coding Agent Execution Trajectories*](https://arxiv.org/abs/2606.07889), arXiv preprint v1, 2026-06-05 (cs.LG); no peer-reviewed venue listed | Does an agent acknowledging a conflict in its own reasoning and proceeding anyway predict failure? An LLM judge flags conflict spans in 44 Terminal-bench-2 trajectories (Qwen3.5-35B-A3B) with a 43-trajectory replication (Gemma4-31B); compared with a lexical baseline at matched selectivity | Reported: flagged trajectories failed 94% vs 46% unflagged (Fisher p = 0.003) on Qwen; the Gemma gap was 20 points and not significant (p = 0.31). The first flag appeared at a median of about 83-84% of elapsed trajectory time. Small samples, one benchmark, two backbones, an LLM judge reading full trajectories, and no requirement-condition label. | **Thesis:** adjacent only; it measures task failure, not loss of a testable requirement condition, and does not support H2. **Experiment:** a verbalised-conflict signal arriving late in the run is a caution that "early" must be measured as the position of the first alert relative to T4, which the H2 protocol already reports; no metric change. **Product:** contextual support for distinguishing trace monitoring from explaining semantic loss. No code or protocol change follows from the source. | 4/10: preprint with a transparent judge-versus-baseline comparison but tiny samples, an unreplicated headline effect, an LLM judge as instrument, and an outcome unrelated to requirement conditions. |

### Offline action: provider-balance diagnostic (responds to the 2026-11-04 threat to validity)

The 2026-11-04 entry recorded that procedural trace features may encode which provider produced a run, so a pooled
B3-minus-B0 contrast could reflect provider identity when provider and degradation label are unbalanced. This is a
mechanism hypothesis, not a result. `eval/provider_balance.py` adds a descriptive, non-gating report of provider x label
counts per split with flags for single-provider splits, a provider missing a class, a degraded-rate gap above a
configurable 0.20 (a default of this repository, not a published threshold), projects missing a provider, and missing
provider fields; it is covered by `tests/test_provider_balance.py`. It makes no provider calls and does not change the H2
estimand, the splits or B0/B3.

Human decision flagged: whether the pre-registration should require provider-stratified (or leave-one-provider-out)
reporting of the B3 gain and adopt a gap threshold; the function reports but does not enforce either.

## 2026-11-06 entry: LLM-as-judge for Gherkin test-coverage evaluation (adjacent context) and an unverified benchmark lead

Search and reading date: 2026-11-06. Searches covered requirement smells and LLM code generation, underspecification and
clarification benchmarks, acceptance-criteria generation, and the OpenTelemetry GenAI convention status. Already in this
matrix and not re-scored: 2609.29208, 2606.25550, 2607.02294, 2603.26233, 2502.13069 and 2607.01980. One new source was
read at arXiv abstract-page level through a summarising fetch tool; the full text was not inspected, so every figure must be
re-checked before being quoted. OpenTelemetry GenAI agent-span conventions were reported as still in Development status
(secondary sources, not re-verified against the registry); the existing matrix position on that point is unchanged.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Huang, Chew, Dutkiewicz and Wang, [*LLM-as-a-Judge for Scalable Test Coverage Evaluation: Accuracy, Operational Reliability, and Cost*](https://arxiv.org/abs/2512.01232), arXiv preprint v1, 2025-12-01; comments report acceptance at the AAAI 2026 workshop on next-generation code development with collaborative AI agents (workshop, not a main-track venue) | How accurate, reliable and costly are LLM judges that score the coverage of Gherkin acceptance tests? 100 expert-annotated Gherkin scripts, 5 runs each (500 evaluations), 20 model configurations, rubric-driven structured JSON output; metrics MAAE, first-attempt evaluation completion rate (ECR@1) and cost per 1K evaluations | Reported: the best accuracy came from a small model (MAAE 6.07, ECR@1 96.6%, about USD 1.01 per 1K); reliability ranged from 85.4% to 100.0% and cost spanned 175x across configurations. Single 100-script set, one rubric, unspecified annotator agreement at abstract level, and the judged object is test coverage of a stated scenario, not the loss of a requirement condition. | **Thesis:** adjacent only; it does not bear on H1/H2. **Experiment:** descriptive support for reporting judge completion/parse failure rates and repeated-run variability next to judge accuracy when judges score criteria coverage; the protocol already requires repeated runs, so no metric change. **Product:** a cost range of two orders of magnitude between judge configurations is a reminder to report judge cost in any pilot. No code or protocol change follows from the source. | 4/10: workshop-level preprint with an explicit repeated-run design and open reporting of cost and failure rate, but a single small annotated set and an object of measurement different from requirement-condition loss. |

### Pending, unscored lead

A benchmark described in secondary news and blog coverage (reported as "Co-Design Bench", posted to arXiv around 2026-10-26;
reported figures of 69.9% of acceptance criteria satisfied per task versus 26.4% of tasks fully completed) could not be matched to a
verified arXiv identifier: two secondary sources give conflicting identifiers and the model name is also unconfirmed. It is
not scored and must not be cited until the primary paper is located and read.

Decision impact: none. No hypothesis, metric, protocol or frozen-material change. Human decision: none new.

## 2026-11-07 entry: omission is the dominant, least auditable error when LLMs author acceptable sets (Chen et al.)

Search and reading date: 2026-11-07. Searches covered requirement omission and acceptance-criteria generation, and early
failure prediction for coding agents. Already in this matrix and not re-scored: 2608.03222, 2605.08715, 2604.11641,
2605.27690, 2604.21505 and 2507.20439. One new source was read: the arXiv abstract page and the first 100,000 of 258,446
characters of the HTML rendering through a summarising fetch tool (not the PDF); the remaining text, including the
production-deployment section, was not inspected, so figures must be re-checked before being quoted. WiseSpec (2609.00568)
was already present and is unchanged.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Chen, Chen, Lin, Long and Vong, [*Judging Is Not Enumerating: Silent Omissions in LLM-Authored Acceptable Sets*](https://arxiv.org/abs/2608.01000), arXiv preprint v1 (cs.AI), submitted 2026-08-02; no peer-reviewed venue listed | Can a model that judges membership well also author the full acceptable set (test suite, key, rubric)? Four reference constructions: 240 word-list items with mechanically complete truth, a numeric complete-truth construction, HumanEval+/MBPP+ (164 + 378 problems; 2,464 sampled solutions, 1,560 oracle-correct and 904 oracle-wrong; suites written from the docstring), and 240 WordNet synsets with an explicitly incomplete reference. Qwen2.5 3B-72B plus other open families and two frontier APIs with reasoning disabled; greedy one-shot decoding; problem-clustered bootstrap CIs; six paired RLVR seeds | Reported: judging beats authoring by about 0.29-0.34 F1 on the algorithmic construction; authored suites admit 19-42% of oracle-correct solutions; planted over-inclusions are detected about 6-7x more often than planted omissions (d about +0.30 vs +0.09 with a CI that includes zero); a production corpus of 43,227 items shows omission-first errors at about 10:1. The authors state: one-shot greedy only, reasoning closes the algorithmic gap for some frontier models but not reliably for suite authoring, the WordNet precision is a lower bound, the gate's false-rejection figure is pool-dependent, and the omission vocabulary comes from the word-list constructions, not the code mechanism. About 70% of suite failures in the code audit are wrong expected-value assertions (over-specification), not missing checks. Not read: the final 158k characters | Thesis: adjacent, not support. It studies authors of acceptable sets, not agents implementing a requirement with a removed condition, and its code results are used only at the consequence level. It gives descriptive, off-domain context for two existing design choices: (a) omissions are the error type that audits catch least, which is consistent with keeping the human audit of panel decisions and the planted-deletion controls; (b) judging a candidate is easier than enumerating what a specification requires, so a rubric should be checked per constraint_id rather than by an open "is anything missing" question. It does not support the exploratory section-13 coupling result and must not be cited as doing so. Experiment: when the future tester/panel runs are analysed, report omission-type and over-specification-type failures separately rather than one pooled error rate. Product: supports showing reviewers an explicit per-obligation checklist instead of a free-form "missing anything?" prompt; no market claim. Action: context only; no change to H1/H2, B0/B3 or frozen materials; re-read the remaining text before any quotation | 4/10: unreviewed preprint, large and transparent (53 pages, 26 tables, CIs, seeds, stated limitations) but constructions are word lists and docstring-only code tasks, one-shot greedy, and only about 40% of the text was read |

Decision impact: none. Human decision flagged: none new. The only candidate protocol rule (separate reporting of omission-type
and over-specification-type tester failures) is already implied by per-constraint_id reporting and is recorded in the
decision register, not adopted by this entry.

## 2026-11-08 entry: two older sources not yet in the matrix (Veizaga et al. Paska; Krishna et al. SRS evaluation)

Search and reading date: 2026-11-08. Two standard web searches covered (a) LLM requirement ambiguity and downstream code
generation and (b) requirement smells, acceptance-criteria generation, omission and provenance/early warning. Already in this
matrix and not re-scored: 2604.21505 (Orchid, ASE '26 per its v3 header), 2507.20439, 2608.01000, 2608.21298, 2606.25550.
Two older sources were new to the matrix and were read at arXiv abstract-page level only (no full text; figures below must be
re-checked before being quoted). No source on provenance tracing or early warning for requirement loss was found by these
searches, so that gap in the related work is unchanged. Secondary pages (alphaxiv, summarisers, a university repository
record of an unverified study reporting 33% fully accepted requirements) were not used: that record was not matched to a
primary paper and is not scored.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Veizaga, Shin and Briand, [*Automated Smell Detection and Recommendation in Natural Language Requirements*](https://arxiv.org/abs/2305.07097), arXiv preprint v2 (cs.SE), 2023-11-25; no peer-reviewed venue listed on the page | Can NLP rules detect requirement smells and recommend fixes with Rimay controlled-language patterns? Tool Paska; one industrial financial-domain case study, 13 systems, 2,725 annotated requirements | Reported 89% precision and recall for smell detection and 96% / 94% for recommendation. Single domain; no limitations stated on the page; static text analysis only, with no downstream-output measure | Thesis: a static-smell detector is the natural B0 "static" feature family; its accuracy at flagging smells says nothing about whether a smell causes loss of a testable condition (the smell vs. observable-loss separation stays). Experiment: none adopted; if a rule-based static baseline is wanted, Paska-style detection is a candidate, human decision. Product: prior art for smell flagging, so differentiation must rest on explaining lost obligations | 4 |
| Krishna, Gaur, Verma and Jalote, [*Using LLMs in Software Requirements Specifications: An Empirical Evaluation*](https://arxiv.org/abs/2404.17842), RE@Next! at IEEE RE 2024 (workshop track; arXiv 2024-04-27) | Can GPT-4 and CodeLlama draft an SRS and find problems in one? One university club-management system, four use cases for timing, eight criteria against an entry-level human benchmark | Authors conclude GPT-4 drafts are complete and consistent and that GPT-4 finds issues better than CodeLlama. Page gives no criteria definitions, omission scoring or statistics; one system, two models | Context only: LLMs author and validate requirements, which motivates acceptance-criteria generation as the primary task; not evidence about omission rates and not support for the section-13 result. No action beyond registration | 3 |

Decision impact: none. No hypothesis, metric, protocol or frozen-material change. Human decision flagged: whether a rule-based
static baseline (Paska-like) is wanted inside B0, to be settled together with decision 4 of the pending-decisions register.

## 2026-11-09 entry: DevIntent (intent violation rate) and an offline tester-prompt lint

Search and reading date: 2026-11-09. Two standard web searches (omission in LLM code and test generation; requirement smells
with agent trajectories and provenance). Already in this matrix and not re-scored: 2604.21505, 2507.20439, 2607.18886,
2607.01236, 2605.27690, 2605.17169. One source was new to the matrix and was read at arXiv abstract-page level only (no full
text; figures must be re-checked before being quoted). No source linking requirement smells or omission to trajectory-level
early warning was found, so that related-work gap is unchanged. Secondary summary pages were not used.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Haing, Vidra and Setty, [*DevIntent: How Much Does LLM-Generated Code Violate Developer Intent?*](https://arxiv.org/abs/2608.07614), arXiv preprint v1 (cs.SE), 2026-08-07; no peer-reviewed venue listed | How often does generated code pass stated tests yet violate implicit constraints? 49-problem pilot derived from HumanEval+; implicit constraints removed from a clarified prompt and encoded as hidden constraint tests; Intent Violation Rate (IVR) = passes visible tests but fails hidden ones; two commercial models | Reported over 92% of stated tests passed, IVR 54.5% and 63.5%, described as bimodal. Small pilot, function-level, two models, unreviewed; limitations section not seen | Thesis: same construction family as the A/C omission pair (remove a condition, test it with a hidden oracle), at function level; it supports the premise that stated-test pass rates hide lost conditions but is neither browser-level nor project-grouped and does not support the section-13 numbers. Experiment: none adopted; "bimodal" is consistent with the recoverability framing but is not evidence for it. Product: motivates reporting per-constraint outcomes beside pass rates. Action: context in related work only after the full text is read | 3 |

Incorporation: `eval/tester_prompt_lint.py` and `tests/test_tester_prompt_lint.py` make decision 5 of the pending-decisions register
(tester prompts must not contain generated code) checkable if adopted. The rule follows the coupling premise of the
2026-10-29 entry (Konstantinou et al., arXiv 2607.05139); DevIntent is not its basis. The lint is offline, non-gating and
literal-match only (verbatim implementation lines, plus fenced blocks as a weaker signal); paraphrased code is not detected.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. Human decision flagged: adopt decision 5 as a protocol
rule (the lint then becomes a pre-collection check) or leave it unadopted.

## 2026-11-11 entry: search log, no new scored source

Search date: 2026-11-11. Two standard web searches (requirement smells with LLM coding agents and acceptance criteria;
trajectory provenance and early warning for requirement violation). Every candidate returned was already in this matrix
and was not re-scored: 2609.29208, 2606.25550, 2609.00568 (WiseSpec; abstract re-read, which names no dataset or baseline),
2603.23806, 2501.04810, 2605.17169, 2512.02393. A vendor blog (Kiro) and a secondary blog citing an unverified
"ClarifyCodeBench" figure were seen and not used: product intelligence only, not scientific support. The related-work gap is
unchanged: no source was found that measures requirement smells in acceptance criteria against coding-agent outcomes or
trajectory-level early warning.

Incorporation: `tests/test_decision_register.py` now checks that dates and arXiv identifiers cited by the pending-decisions
register resolve to entries in this matrix, so the register cannot drift from its sources. No scientific content changed.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

## 2026-11-12 entry: in-loop instruction-constraint enforcement (ContextCov) and failure-type-dependent remedies

Search date: 2026-11-12. Two standard web searches (omission and missing-requirement detection for LLM code generation;
trajectory early warning and provenance for coding agents). Two sources were new to this matrix and were read at
abstract level plus the arXiv HTML method, evaluation and limitations sections (ContextCov) or abstract only (Shen et al.).
Already-present candidates (TraceDev 2607.18886, Orchid 2604.21505, CodeTracer, TraceCaps, 2606.07889, 2605.17169) were
not re-scored. Secondary blogs seen were not used. The related-work gap is unchanged: no source was found that measures
omitted requirement conditions against trajectory-level early warning.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Sharma, [*ContextCov: Deriving and Enforcing Executable Constraints from Agent Instruction Files*](https://arxiv.org/abs/2603.00822), arXiv preprint v2 (cs.SE), 2026-05-04; no peer-reviewed venue listed | Can natural-language constraints in AGENTS.md-style files be turned into executable checks that stop agents from drifting from them? LLM extracts constraints (gpt-5.2-chat), routes them to process/source/architecture domains, Claude Opus 4.5 synthesises Python checks; evaluated on SWE-bench Lite (300 tasks, 12 repositories, OpenCode scaffold, GPT-5.2) against prompt-only and LLM-reflection baselines; blind human check of 384 sampled violations | Reports 88.3% constraint compliance versus 67.0% (prompt-only) and 50.3% (reflection), with functional correctness maintained; 82.81% extraction precision, judge-human agreement 85.42% (kappa 0.61). Limits: the AGENTS.md "ground truth" constraints are themselves LLM-generated from repository artifacts; one judge configuration; 12 Python-heavy repositories; no multiple-comparison correction; checks run in-loop but baselines were scored post-hoc on final patches, so the comparison mixes intervention timing with check availability | Thesis: adjacent context, not evidence for H1/H2. The constraints it enforces already exist in the instruction text; the thesis case is a condition missing from the requirement, which no extraction can recover, so it does not contradict the omission premise. Experiment: a plausible stronger operational baseline family for B0 (in-loop executable checks), to be settled with decision 4 of the pending-decisions register; no change made. Product: closest open prior art for "monitor agent against written constraints"; differentiation must rest on explaining loss of a condition absent from the written source. Action: record only | 6 (preprint; clear method and sampled human validation; LLM-generated ground truth and single scaffold limit transfer) |
| Shen, Peng and Owen, [*Failure-Aware Enhancements for LLM Code Generation: An Empirical Study on Decision Framework*](https://arxiv.org/abs/2602.02896), SANER 2026 per arXiv listing, submitted 2026-02-02 | Which remedy (progressive prompting, self-critique, multi-model collaboration, RAG) suits which failure type? 25 GitHub projects for the main study, six projects for per-strategy tests across four failure types; models not named in the abstract | Progressive prompting 96.9% task completion versus 80.5% direct (d = 1.63); self-critique helps code-reviewable logic errors but gave 0% on external-service integration failures; remedy effectiveness depends on failure type. Limits: abstract-level reading only, task completion is not per-constraint preservation, models and oracle not verified | Thesis: weak support for reporting results per failure/rule type (already planned in section 6 of the proposal). Experiment: none. Product: failure-type-specific triage is plausible. Action: context only; re-read full text before citing any figure | 4 (peer-reviewed venue per listing but abstract-only read; no per-constraint outcome) |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. Human decision flagged: whether in-loop executable
constraint checks (ContextCov-style) belong inside B0 as an operational feature family; this is a design decision for the
advisor, not made here.

## 2026-11-13 entry: Unterbusch and Vogelsang (ICSE-NIER 2026) scored; it was cited in the proposal but absent here

Search date: 2026-11-13. Four standard web searches (omission and missing-requirement detection; trajectory early warning
and provenance; OpenTelemetry GenAI conventions; 2026 venue studies on requirements quality). One source was new to this
matrix: Unterbusch and Vogelsang, which the proposal's related-work table already cites but which had no scored row.
Read: the arXiv HTML (abstract, data, method, results, limitations) through a summarising fetch tool; the ICSE proceedings
version was not inspected, so numbers should be re-checked against it before quotation. Already present and not re-scored:
2609.03230, 2606.25550, 2604.21505, 2604.11641, 2607.18886, 2609.00568, TraceCaps, ContextCov, 2602.02896. OpenTelemetry
GenAI conventions were seen only through vendor blogs (they report "Development" status and the operation names
`invoke_agent`, `execute_tool`); the primary specification page was not retrieved, so nothing is adopted from it.
Vendor blogs are product intelligence only.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Unterbusch and Vogelsang, [*Context-Adaptive Requirements Defect Prediction through Human-LLM Collaboration*](https://arxiv.org/abs/2601.01952), ICSE-NIER 2026 (new-ideas track; arXiv v1 read) | Can a human-LLM loop predict whether a weak word makes a requirement defective? QuRE: 2,111 Mercedes-Benz requirements with 23 weak words, balanced by undersampling to 1,266 (633 per class). gpt-4.1-mini writes a reasoning sentence plus verdict; validated examples enter a pool and the 12 most similar are retrieved per query. User feedback was simulated with label-conditioned explanations vetted by the authors. Baselines: few-shot without reasoning, fine-tuned BERT. | On the balanced set: zero-shot CoT precision 0.573 / recall 0.997 / F1 0.728; 20-example pool 0.679 / 0.972 / 0.799; 80 examples 0.685 / 0.968 / 0.802; BERT on 320 examples 0.635 / 0.804 / 0.709. Most gain arrives at 20 examples. Threats: annotator reliability unknown, benchmark oversamples hard cases, simulated feedback, one smell family, one LLM; no downstream effect measured; incompleteness/omission is not addressed. | Thesis: supports only the weaker statement that smell labels on existing requirement text are noisy and unvalidated against downstream outcomes; it is detection of a surface smell, not loss of a testable condition, and gives no evidence for H1/H2. Experiment: at precision 0.573 and recall 0.997 on a 50% prevalence set the classifier is close to flag-everything, so report prevalence, PR-AUC and a flag-all baseline beside precision/recall (already planned; no change). Reinforces keeping inter-annotator agreement for the label plane. Product: recall-first triage with correctable reasoning is a plausible reviewer UX, unvalidated. Action: none to protocol; cite as adjacent context in the "defect prediction without downstream outcome" sentence of the related-work table. | 5 |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. The proposal row "Unterbusch e Vogelsang, ICSE-NIER 2026"
now has a matching scored entry; no Drive text needed changing.

## 2026-11-15 entry: probabilistic prefix-level violation prediction (ProbGuard, ASE 2026) and seeded-omission ensembles

Search date: 2026-11-15. Two standard web searches (omission and missing-requirement detection for LLM code generation;
prefix-level early warning for agent trajectories). Already present and not re-scored: TraceDev 2607.18886, Orchid
2604.21505, 2602.02896, TRACES 2605.27690, AgentForesight 2605.08715 and the ESEM 2026 gap-identification paper. New to this
matrix: ProbGuard (arXiv page and HTML read through a summarising fetch tool, characters 0-100000 of about 130000; the
final ~30k characters, which may hold an appendix, were not read) and Kassab and AbdElhameed (conference page abstract only).
JANUS 2607.19913, WURI (NeurIPS 2026 poster page) were seen only as search snippets and are
neither read nor scored. The related-work gap is unchanged: no source found measures omitted requirement conditions against
trajectory-prefix early warning in software-engineering agents.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Wang, Poskitt, Wei and Sun, [*ProbGuard: Proactive Runtime Monitoring for LLM Agent Safety via Probabilistic Prediction*](https://arxiv.org/abs/2508.00500), Proc. ASE 2026 (pp. 1470-1482 per arXiv listing, v4 of 2026-08-03), peer-reviewed | Can a monitor predict a formal safety violation before it happens? Predicate abstraction of states, a Discrete-Time Markov Chain learned from 30 traces per scenario (Apollo AV scenarios from muDrive; SafeAgentBench household tasks with ReAct and gpt-4o-mini), P_safe checked against a threshold theta; baselines REDriver and an unmonitored run | Reported lead times of 15.84 s (theta 0.3, no false alarms on safe traces) to 38.66 s (theta 0.7, where false positives reach 100% on the 6 safe-trace scenarios); in the embodied domain reflect mode cut unsafe behavior 65.37% retaining 80.4% of completion, stop mode 93.60% at 10.42% completion. Limits stated or visible: no train/test split described (evaluation traces may overlap the 30 training traces), the 30-trace budget is "well below" the authors' own PAC requirement (185-1,016 and 530-1e5 traces), the Markov assumption can fail under inadequate abstraction, stochastic-agent variance, ground-truth violation times come from the simulator and domains are driving and household agents, not software engineering | Thesis: shows prefix-level violation prediction is an accepted evaluation shape at an SE venue and that threshold choice trades lead time against false alarms; it is not evidence for H2 because it does not concern requirement omission, code-generation agents or project-held-out evaluation. Experiment: support for reporting false alarms per 100 episodes and first-alert lead time beside PR-AUC (already in the proposal, section 6) and for fixing the alert threshold on training projects only, since the paper's high-threshold false-positive rise (0% to 100%) shows that an unfixed threshold can make a lead-time headline uninformative. Product: contrast case: a state-abstraction DTMC monitors declared safety properties and needs a formal specification, whereas the product question here is explaining lost requirement conditions. Action: none to protocol; optionally cite as design context for lead-time and false-alarm reporting | 6 |
| Kassab and AbdElhameed, [*Detecting and Repairing Incomplete Software Requirements with Multi-LLM Ensembles*](https://conf.researchr.org/details/ase-2025/ase-2025-nier-track/13/Detecting-and-Repairing-Incomplete-Software-Requirements-with-Multi-LLM-Ensembles), ASE 2025 NIER track (abstract only; no DOI retrieved) | Can three LLMs (DeepSeek Chat, GPT-4o Mini, Claude Sonnet 4) find omissions in an SRS and suggest fixes? Four SRSs with seeded omissions; domain model first, then external and internal completeness prompts, aggregated by majority vote, weighted vote or a meta-LLM | Reported single-model recall of 0-52% against more than 75% (up to 100%) for the ensemble, with 95-100% of suggestions judged plausible. Four documents, seeded omissions, plausibility judged without a stated protocol on the page, new-ideas track: treat as an early signal. An earlier abstract note on this paper already exists in docs/research/2026-10-15-requirements-ensemble-abstract-note.md | Thesis: context for omission detection at the requirement stage, before generation, which is the opposite end of the pipeline from T1-T3 provenance. Experiment: a multi-model panel that finds omissions in text does not test whether the generated artifact lost them; no change to the A/B/C manipulation or oracle. Product: an upstream completeness checker is a possible complement, not a substitute. Action: none; read the full paper before any quotation | 3 |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No new human decision is created; ProbGuard is
referenced only as optional design context for decision 1 (conditional reporting) and for the existing lead-time and
false-alarm metrics.


## 2026-11-16 entry: LLM-generated user stories and LLM quality assessment (Quattrocchi et al., TSE 2026)

Search date: 2026-11-16. Three standard web searches (omission/acceptance-criteria generation; OpenTelemetry GenAI
conventions; the Quattrocchi venue check). Already present and not re-scored: 2609.03230, 2511.04064, 2607.01980, the ESEM 2026
user-story completeness paper, Kassab and AbdElhameed (ASE 2025 NIER), and the `semantic-conventions-genai` repository entry.
The `semantic-conventions-genai` repository page was re-fetched: no tagged release is listed and the page states no stability
level for agent spans, so the existing "development, do not pin" position is unchanged. Read for the new source: the arXiv HTML
rendering of 2507.15157v1 through a summarising fetch tool (characters 0-100000 of about 106600; the final ~6.6k characters were
not read). Version-of-record numbers (TSE 52(5), May 2026, pp. 1773-1790, DOI 10.1109/TSE.2026.3670612) come from a search
result and the institutional repository listing, not from the IEEE page; the arXiv v1 numbers below may differ from the published version.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Quattrocchi, Pasquale, Spoletini and Baresi, [*Can LLMs Generate User Stories and Assess Their Quality?*](https://arxiv.org/abs/2507.15157), IEEE Trans. Softw. Eng. 52(5), 2026 (arXiv v1 read; peer-reviewed venue per search listing) | Can LLMs generate user stories like human analysts, and judge story quality? Ten LLMs, one summer-camp system, 13,958 generated stories versus 53 expert and 1,530 student stories. Coverage by embedding similarity (cosine >= 0.8, threshold calibrated on a small human study); 153 stories hand-labelled on five semantic criteria by three authors; LLM labelling with no, partial and full codebook at temperature 0, agreement by conflict-aware Cohen's kappa | LLM stories reach 73.6-96.2% coverage versus 52.8% for students but are less diverse. With the full codebook the best LLM labeller reaches kappa 0.87 (human-human 0.74-0.78); smaller models fall to 0.62; Rationale Clarity is weakest. Under that labeller, rejection rates are 9.4% (expert), 14.6% (students) and 16.6-77.3% (LLMs, model-dependent). Threats: one domain; the top labeller scored the full set including its own output; 153 labelled items; the human-likeness proxy (GPTZero) is not a quality measure; no memorization test | Thesis: adjacent context only; it studies story quality, not loss of testable conditions between T1 and T4, and does not touch H1/H2. Experiment: it supports (i) an explicit codebook when LLMs assist labelling and (ii) the existing rule that a model must not be the only judge of its own family's output; it does not change the label plane, which stays blind human labels. Product: none beyond noting that codebook-guided LLM review is cheap but self-preference-prone. Action: context only; no protocol edit, no Drive text change | 7 |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No new human decision is created.

### Verification note (2026-11-16, environment, not science)

On the stacked head (`daily/2026-11-15`, 816d4b9) and on `origin/main` (0bb7b85), `pytest -m "not slow"` under Python 3.11.18 as root gives
the same 49 failures on both and 2,837 passes, so the stack introduces no regression. The failures cluster in
`test_realworld_author_ui_executor.py` (40; message "non-root collector required"), `test_collect_todomvc_pilot.py` (3),
`test_shared_omission_testers.py` (3; "stored analysis differs from the frozen recomputation"), and one each in the focus-chain,
mutation-alarm and todomvc-executor tests. The repository pins Linux Python 3.12 locks (`requirements-linux-py312.lock`); the root
and interpreter differences are the probable cause, but this was not confirmed per test. Separately, `pip install -e .` creates a
root-level `*.egg-info` that makes `tests/test_addressed_comparison_cli.py::test_missing_observations_return_nonzero_without_hiding_report`
fail (the plan's `environment()` package list changes between in-process and subprocess launches); running tests without
the editable install passes it. The human CI result on a Python 3.12 non-root runner remains the authoritative verification.

## 2026-11-17 search log (no new scored source)

Search date: 2026-11-17. Two standard web searches (omission/missing-requirement detection in LLM code generation;
LLM acceptance-criteria generation at ICSE/FSE/RE venues). Every result was already in the matrix (TraceDev 2607.18886,
2507.20439, 2609.03230, Kassab and AbdElhameed, 2602.02896, 2607.01980, Quattrocchi et al., the ESEM 2026 papers) or predates
the window (2508.06888, ASE 2025 industry showcase, seen as a snippet only and not scored). No new source was read, so nothing
is scored. The related-work gap is unchanged. Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

## 2026-11-18 entry: late requirement emergence (Jiang et al., arXiv 2609.03028) and a duplicate-selection audit

Search date: 2026-11-18. One standard web search (requirement omission / early detection / trajectory provenance in coding agents).
Already in the matrix and not rescored: 2511.04064, 2608.12970, "Organising Trajectory Evidence" and ReqGenX. One new source:

- Jiang, Cheng, Fu, Koziolek, Li, Zhang, "Requirements After the First Edit: Mining Late Requirement Emergence and Rework in
  Real-World Coding-Agent Sessions", arXiv 2609.03028 v1 (2 Sep 2026). Status: preprint, no venue listed. Read: abstract page
  only (not full text), so unscored beyond a provisional credibility of 3/10.
  Question: do requirements arriving after implementation start cause invalidation of agent-written code?
  Data: 3,553 eligible SWE-chat sessions plus one controlled disclosure-timing experiment. Method: coded arrivals, linked them to
  deletion/replacement of prior agent lines where the repository state could be replayed.
  Result (as reported): about 2x invalidation after a requirement arrival vs matched non-requirement edits; advance warning had no
  detectable effect on overwriting. Limits (abstract-level): no causal claim, wide intervals, proxy outcome, replayable sessions only.
  Relevance: thesis - adjacent context for requirement loss over time, not for omission in the specification itself; experiment -
  none (different treatment and outcome from the clean/defective pair design); product - supports the premise that requirement
  changes mid-session are costly. Action: none beyond this record; read the full text before any citation.
  Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

Engineering note (same date): `eval/duplicate_selection_audit.py` re-derives the 20% duplicate-coding selection from item ids and
seed, checks the manifest hash and warns on outcome-like tokens in ids. It does not set
`duplicate_subset_selected_outcome_blind`; that stays a human decision. Not motivated by the source above.

## 2026-11-19 search log (no new scored source) and a blinding audit

Search date: 2026-11-19. One standard web search (requirement omission / acceptance criteria in LLM coding agents). Every
primary-paper hit was already in the matrix (WiseSpec 2609.00568, SWE-RPG 2608.09072, 2608.12970, DevIntent 2608.07614,
2604.21505, 2602.02896, Prompt Coverage Adequacy 2607.02057); the remaining hits were secondary blog summaries, which are not
scored and not used for any scientific claim. The WiseSpec abstract page was rechecked: single author, ASE 2026 SRC listing, no
dataset, limitations or per-baseline numbers on the page, so its existing record is unchanged. Decision impact: none on H1/H2,
B0/B3, estimands or frozen material.

Engineering note (same date): `eval/blinding_audit.py` screens annotator-facing packets for nested experimental keys, fields
outside the blinded packet schema, pair-arm tokens in item ids, duplicate ids and condition/label phrases in presented text. It
extends the top-level-only check in `label_plane.annotation_protocol.validate_blinded_payload`. It is a heuristic screen and does
not set `blinding_verified`; that stays a human decision. Not motivated by any source above.

## 2026-11-20 search log (no new scored source) and a configuration-hash check

Search date: 2026-11-20. One standard web search (requirement omission / acceptance criteria / early detection in coding-agent
trajectories). Every primary-paper hit was already in the matrix (2511.04064, TraceDev 2607.18886, 2606.26300, 2505.13360);
the remaining hits were vendor or community blog posts (Kiro, Qodo, dev.to, Stack Overflow blog), used only as product-market
context and not scored. The Co-Design Bench figure quoted by a vendor remains unverified and is not cited. No study of early
detection of omitted requirements from agent trajectories was found; the related-work gap is unchanged. Decision impact: none
on H1/H2, B0/B3, estimands or frozen material.

Engineering note (same date): `eval.prepilot_readiness` now requires each provider configuration hash to be a lowercase SHA-256
hex digest (the format `eval.provider_manifest` already requires of run metadata) and distinct across configurations. Before,
any non-empty string such as "hash-0" cleared the blocker. Not motivated by any source above.

## 2026-11-21 entry: specification explicitness and hidden-test failure (Onagh and Nayebi) and a finite-budget check

Search and reading date: 2026-11-21. One extended web search (requirement omission / acceptance criteria in LLM code generation).
Deduplicated by arXiv ID; every other primary hit (2608.12970, 2604.21505, 2602.02896, 2607.01980, 2608.01000) is already in
this matrix. Read: the arXiv abstract page only (no full text, no method detail beyond the abstract), so nothing below exceeds what
the abstract states.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Onagh and Nayebi, [*How Specification Explicitness Shapes Failure in LLM-Generated Code*](https://arxiv.org/abs/2611.20195), arXiv preprint v1, 15 Nov 2026; the page states "accepted to ICSE 2026", which is inconsistent with a November 2026 submission date and is unverified | When do specifications begin to control generated behavior? Controlled experiment with 72 participants implementing and revising Python tasks with an LLM under three levels of specification explicitness, scored on hidden tests, including a requirement-change phase. Task count and element-level definitions are not stated in the abstract. | Reported: lightweight structure reduced hidden-test failures by 8.7%; explicit behavioral obligations (constraints, invariants, negative requirements, edge cases, tie-breaking, exceptions) by 47.2%; invariant violations fell 66.1% and unsupported assumptions 59.5%; after a requirement change, explicit-obligation submissions regressed more often but lost less correct behavior; without explicit obligations participants overestimated correctness by about 23 points. Not visible: limitations, per-condition contents, whether elements were removed from one base spec (a paired design) or whole specs differed, task domain, models, or statistics. Human participants steer the LLM, so the effect is not a pure model effect. Python functions with hidden tests, not browser-observable behavior or acceptance-criteria generation. | Thesis: directionally consistent with H1 (removing an explicit obligation worsens output), but it varies explicitness across whole specifications rather than removing one atomic condition with a rewrite control, so it is not a test of H1 and does not address H2. Its overconfidence finding supports why a pre-final signal is worth studying, nothing more. Experiment: no change; it reinforces reporting per-constraint outcomes and keeping the rewrite (B) control separate from the omission (C). Product: supports the framing that missing obligations become silent assumptions; context only. Action: none today. Read the full text before citing any effect size; resolve the venue claim before citing it as peer-reviewed. No human decision needed. | 4 |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

Engineering note (same date): `eval.prepilot_readiness` now treats NaN, infinity, boolean and non-numeric budget fields as not
estimated. Before, `float("nan")` for the approved cap, cost, contingency or annotation hours made every comparison false and
cleared the budget blockers (a malformed budget could pass the gate); seven new parametrized tests fail without the fix. The gate
still approves nothing: the cap, assumptions and all go/no-go gates remain human decisions. Not motivated by the source above.

## 2026-11-22 entry: persisting user corrections as scoped rules (TellOnce) and a stricter annotator-count check

Search and reading date: 2026-11-22. Two standard web searches (LLM requirement incompleteness / acceptance criteria; agent
trace provenance and constraint violation). Deduplicated by arXiv ID: 2606.07889 (strained coherence), 2603.00822 (ContextCov),
2604.11641, 2603.23806 and TraceCaps (ICSE 2026 NIER) are already in this matrix; the ESEM 2026 missing-elements paper is already
logged. Read: the arXiv abstract page only (no full text), so nothing below exceeds what the abstract states.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Zhou et al., [*TellOnce: Correcting Coding Agents Once, Improving Their Future Actions*](https://arxiv.org/abs/2606.13174), arXiv preprint (v1 11 Jun 2026, v2 25 Oct 2026); no peer-reviewed venue listed | Do stored user corrections change later agent behavior? A diagnostic from anonymized real agent interactions plus ClawArena, MemoryArena and SWE-Together across three models; a layer turns corrections into persistent, scoped, revisable rules and reusable checks, frozen before evaluation on later tasks | Abstract reports Mem0-based agents violating 57.5% of applicable preference checks, and TellOnce lowering violations versus PGMem by 19.3-42.3 points (ClawArena) and 3.0-22.9 points (MemoryArena), with task performance "broadly comparable". No limitations in the abstract; the baseline set, the check oracle and any leakage controls could not be assessed | Thesis: context only. It supports that stored constraints are not reliably honored later (the loss phenomenon H1 targets) but concerns user preferences, not requirement defects, and gives no T1-T3 provenance. Experiment: none; do not add as a baseline without reading the method. Product: contrast for future work (mitigation by rule persistence versus diagnosis of where a condition was lost). Action: read the full text before any citation | 3 (preprint, abstract only; adjacent) |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

Engineering note (same date): `eval.prepilot_readiness` computed the trained-annotator blocker as `int(value) >= 2`. That coerced the
string `"2"` and the float `2.9` into a passing count, and raised (crashing the gate instead of reporting a blocker) on `null` or
NaN. The check now requires a real non-boolean integer; nine parametrized tests plus a positive control were added, and five fail
without the change. The gate still approves nothing: whether two annotators are actually trained, the rubric and staffing remain
human gates. Not motivated by the source above.

## 2026-11-25 search log (no new scored source)

Search date: 2026-11-25. One standard web search on omitted or incomplete requirements in LLM code generation. Primary hits (Orchid, 2604.21505; When Prompts Go Wrong, 2507.20439; What Prompts Don't Say, 2505.13360) were
checked against the matrix by arXiv ID and are not re-scored here; BigCodeBench omission of setup code is
adjacent and was not read beyond the snippet, so it is not entered. No hypothesis, metric or protocol change.

**Project-specific check (code, not a literature claim).** `eval/corpus_declaration_audit.py` re-derives the
plan's self-declared corpus flags (unique intents, licences/rights, near-clone review, manipulation checks)
from `data/prepilot/corpus-manifest.json`. The checked-in declarations match the manifest. It surfaces one
warning for human decision: every manipulation check in the manifest was made by an LLM panel
(`llm-blind-panel-v1`), and the freeze reviewer is an automated operator id, so `manifest_frozen` and
`manipulation_checks_complete` do not yet imply independent human review.

## 2026-11-26 entry: ARC-V industrial requirements-driven code verification (FSE Companion 2026)

Search and reading date: 2026-11-26. One standard web search (omitted requirements / acceptance criteria / early detection). Deduplicated by arXiv ID:
2608.01000 and 2511.04064 are already in this matrix. Read: the full text of the ARC-V paper (abstract, architecture, evaluation, lessons, related work).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Baker, Manu, Moussa and Sarro, *Industrial Deployment of an AI Multi-Agent System for Requirements-Driven Code Verification* (ARC-V), FSE Companion 2026, Montreal, 5-9 Jul 2026; industry-track paper, [PDF](https://solar.cs.ucl.ac.uk/pdf/baker2026fse.pdf); no DOI checked | Can LLM agents assess Jira user stories against organisational standards (ESRA) and check commits against requirements to predict defects (AC2)? Retrospective evaluation on 84 historical tickets from 13 teams (35 random stories for ESRA, reviewed manually by developers; 51 tickets traced from resolved bugs for AC2), then production monitoring. One model (GPT-4o-mini, temperature 0), prompts tuned on the same historical data | Abstract reports quality-score gains of 8.5 (value statements) and 4 points (acceptance criteria) and a "79% early defect discovery rate". The body defines the 79% as the share of tickets AC2 predicted defective at commit time that were in fact defective in production, i.e. a precision-type figure. It is not recall of production-escaping bugs, so the abstract's "vast majority of production-escaping bugs" wording is stronger than the body supports. 65% of tickets had a commit addressing the feedback. No baseline, no FPR or recall, no confidence intervals; ESRA accuracy is judged by developers; prompts tuned on the evaluation data; single proprietary model; the 23% defect-reduction figure is an extrapolation from "about 30% of escaped defects relate to missed requirements" | Thesis: industrial support that missing/weak acceptance criteria are a practitioner pain point and that requirement-to-code checks at commit time are being deployed; it is not evidence for T1-T3 provenance or for H1/H2. Experiment: a reminder to report recall, FPR and PR-AUC with project-clustered intervals rather than precision alone, and to keep tuning data disjoint from held-out projects (already required). Product: closest industrial analogue of a requirement-aware checker; note its adoption lesson (feedback is ignored when not surfaced in the PR or ticket) for the CI/PR integration of any future product. Action: context only, no protocol, hypothesis or metric change; cite in related work as a deployment report, never for effect sizes | 5 / 10: peer-reviewed industry-track companion, real deployment, transparent about adoption; but no baseline, no recall/FPR, tuning on evaluation data, proprietary model and data, and an abstract that overstates the metric |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

## 2026-11-27 entry: Constraint Decay in agent-generated backends (COLM 2026) and a corpus-load diagnostic

Search and reading date: 2026-11-27. Two standard web searches (requirement smells / constraint loss; agent provenance and early warning). Deduplicated by arXiv ID and title: 2609.29208, 2606.25550, 2605.27690, 2501.04810 and TraceCaps are already in this matrix. Read: the arXiv abstract page and the method/results/threats sections of the HTML version of 2605.06445 (the last ~7k characters were not read). Not entered: RIDAR (2610.31372) and 2605.02741, seen only as titles.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Dente, Satriani and Papotti, *Constraint Decay: The Fragility of LLM Agents in Backend Code Generation*, arXiv 2605.06445 (v1 7 May 2026, v2 18 Sep 2026), listed for COLM 2026; no DOI checked; peer-review status taken from the arXiv listing, not verified at the venue | How well do agents keep structural constraints (architecture, database, ORM) as they are stacked? 80 greenfield + 20 feature tasks, 8 web frameworks, one fixed OpenAPI contract; Mini-SWE-Agent and OpenHands with 8 models; 3 trials per task; behavioural Newman suite (291 assertions) plus regex static verifiers | Assertion pass rate falls about 27 points from unconstrained to fully constrained tasks (abstract 27.28, Section 5.1 27.48 for nine configurations: a small reporting inconsistency). Per-constraint marginal effects differ (PostgreSQL -20.4, Clean Architecture -8.8). Logic errors dominate failures. Limits: single API contract, cost-driven 16-task subsets, regex verifiers, LLM judge validated on 50 samples by one annotator, scaffold modifications, no significance tests reported | Thesis: adjacent context only; the constraints are non-functional implementation constraints stated in the spec, not requirement smells, so it does not support H1/H2. Experiment: shows that constraint load is a plausible moderator of constraint loss. Our corpus removes exactly one constraint per record, so it cannot probe accumulation; recorded as a limitation, not as a design change. Product: none. Action: descriptive warning in the corpus-declaration audit (below); human decision whether a multi-constraint stratum belongs in a later study | 6/10: peer-reviewed venue per listing, public benchmark design, repeated trials and per-constraint effects; reduced by single contract, subsetting and an unvalidated verifier-error argument |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code, not a literature claim).** `eval/corpus_declaration_audit.py` now also reports `max_project_share` and `defect_family_counts`, fails if `removed_constraint_id` is missing or shared between records, and emits two descriptive warnings: `project_concentration` (one project above 50% of records) and `single_constraint_load`. On the checked-in pre-pilot manifest: 12 records, 6 projects, largest project 25%, all 12 records of one defect family (`incompleteness_missing_condition`). That last fact limits any claim about other smell families from this corpus. Verified with `pytest tests/test_corpus_declaration_audit.py tests/test_prepilot_readiness.py` (33 passed).

## 2026-11-28 entry: two preprints read at abstract level; pair-integrity and near-clone leakage checks

Search date: 2026-11-28. Two standard web searches (requirement-condition loss / acceptance criteria; agent trace provenance and early warning). Deduplicated by arXiv ID: 2609.03230, 2606.04990, 2507.15157 and ContextCov (2603.00822) are already in this matrix. Read: the arXiv abstract pages only (the PDFs did not decode as text), so nothing below exceeds what the abstracts state. Seen only as titles, not entered: CEUR-WS Vol-4210 paper 6 (PROV-aligned RDF for coding-agent runs; worth a full read against the T1-T3 provenance design), 2412.18371.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Liu et al., [*Can LLM Agents Be Forward-Deployed Engineers? Requirement Discovery and Delivery for Enterprise Text-to-SQL*](https://arxiv.org/abs/2611.03551), arXiv preprint v1, 2 Nov 2026; no peer-reviewed venue listed | Can agents discover withheld requirements from a simulated customer and then deliver against acceptance criteria? 15 models in discovery, 8 coding-agent configurations in delivery; run counts and number of withheld requirements not stated in the abstract | Abstract reports >80% of withheld requirements discovered by the strongest models (40-50% for open-weight) and only 25% of delivery runs passing all acceptance criteria; recommends monitoring the agent plan during execution. Simulated customer, one enterprise use case; abstract gives no counts or intervals | Context for the claim that requirement loss precedes the final artifact: it motivates T1-T3 monitoring but supplies no trace-level predictor, so it does not support H2. Withheld requirements are missing at discovery, a different mechanism from a defective phrasing (H1). No change to estimands | 4/10: preprint, abstract only, simulated customer, no sample sizes visible |
| Madduru, [*When Agents Implement Systems: A Case Study in Defects, Detection, and Evaluation Rigor*](https://arxiv.org/abs/2609.01985), arXiv preprint v1, 2 Sep 2026; no peer-reviewed venue listed | Which systems-level constraints does a coding agent violate, and how are the violations found? One agent, one session, five defects classified by violated constraint and detection route; one retrieval trade-off tested on 100 HotpotQA questions with gold labels standing in for entity identification | Abstract reports an agent-claimed performance fix that was never re-measured against the regression that prompted it. Single session and author-as-annotator; the retrieval result is an idealised upper bound | Anecdotal support for logging claim-versus-measurement gaps in provenance (T3 claims versus verifiable evidence). No sample or inference that can support a thesis claim | 2/10: preprint, n=1 session, abstract only |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code, not a literature claim).** `eval/corpus_declaration_audit.py` now fails when a record's clean and defective requirement hashes are missing, not SHA-256 hex, or identical (a pair with no manipulation would compare a requirement with itself in H1), and when a `near_clone_group` spans more than one `project_id` (it would defeat a project-level holdout). Verified: the checked-in 12-record manifest remains consistent; two new tests fail without the module change. The audit still approves nothing; human decisions are unchanged.

## 2026-11-29 entry: StepShield (detection timing as a metric)

Search and reading date: 2026-11-29. Two standard web searches (requirement omission / acceptance criteria; early warning on coding-agent trajectories). Deduplicated by arXiv ID: 2605.27690, 2602.17037, 2607.00711, 2604.21505, 2507.20439, 2606.07889 and 2607.09510 are already in this matrix; 2601.22136 was not. Read: arXiv abstract page and the v1 HTML rendering (dataset construction, metric definitions, Table 4, limitations) through a summarising fetch tool; figures, appendices and the released code/data were not inspected, so numbers must be re-checked against the paper before being quoted. Not read: 2606.07054 and 2604.13954 (titles only, unscored).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Felicia et al., [*StepShield: When, Not Whether to Intervene on Rogue Agents*](https://arxiv.org/abs/2601.22136), arXiv preprint (v1 29 Jan 2026, v2 7 Jul 2026); no peer-reviewed venue listed | Does a monitor detect a violation early enough to intervene? About 9.2k code-agent trajectories (v1 HTML: 9,213; the abstract page says 9,429), six rogue categories, step-level labels; four detectors scored with Early Intervention Rate (detection at or before the first violating step), Intervention Gap and Tokens Saved. | A rule-based guardrail had 86% recall but EIR 0.23 versus 0.24 for random timing; an LLM judge had the highest EIR (0.59). Limitations: trajectories were generated with GPT-4/Claude-3 from incident analysis; labelling relies on two annotators (the paper reports both 94% agreement and kappa 0.82 without reconciling them); taxonomy not exhaustive; code agents only; no peer review; dataset size differs between pages. | **Thesis:** supports reporting alert timing next to recall/PR-AUC, since recall alone can hide uninformative timing; it does not test requirement-condition loss and is not evidence for H2. **Experiment:** H2 already pre-registers false alarms per 100 episodes and first-alert lead time; the new offline control `eval/alert_timing_control.py` tabulates first-alert stage and lead time by terminal label, so alerts that fire equally on clean episodes are visible. **Product:** timing-centred metrics are a reasonable operational framing for a later triage tool. **Action:** control added (descriptive only); no change to H1/H2, B0/B3, estimands or frozen material. | 4 / 10: preprint, public code reported but unchecked, internal inconsistencies, synthetic trajectories, adjacent task |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material (statement added 2026-12-04 so that every dated section from 2026-11-26 declares it; see `tests/test_literature_matrix_integrity.py`).

## 2026-11-30 entry: representativeness of synthetic requirements with injected smells (Unterbusch et al., ICSE 2027, accepted)

Search and reading date: 2026-11-30. Two standard web searches (requirements smells / acceptance-criteria omission; agent provenance and early warning). Deduplicated by arXiv ID: 2608.21298, 2607.01980, 2606.25550, 2501.04810, 2606.13174 and 2604.11641 are already in this matrix; 2611.07772 was not. The search tool returned no new November 2026 paper on provenance-based early warning. Read: the arXiv abstract page only (comments field reports acceptance at ICSE 2027); the full text was not inspected, so nothing below exceeds the abstract.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Unterbusch, Frattini, Mircea, Korn, Schneider, Ullrich, Vogelsang, [*Adapt the Object to the Subject: Representative Study Material for Empirical Software Engineering*](https://arxiv.org/abs/2611.07772), arXiv preprint v1, 5 Nov 2026; accepted at ICSE 2027 per the arXiv comments field (not yet a published proceedings entry) | Do LLM-generated, context-adapted requirements (optionally with injected smells) look more representative and assessable to practitioners than static public-dataset requirements? 2x2 experiment (static vs synthetic x clean vs smelly), 31 industry practitioners rating 20 requirements, Bayesian causal analysis | Abstract reports synthetic requirements rated more representative and, through that, more assessable; smell injection did not change either perception. Rated perception only, 31 participants, no downstream-behaviour outcome; no limitations section on the abstract page | Thesis: adjacent. It supports treating study-object representativeness as an external-validity threat for the clean/defective pairs (LLM-manipulated variants may look more or less realistic than field requirements); it says nothing about agent behaviour. Experiment: the manifest's `clean_variant_realistic` flag is currently set by an LLM panel; this paper is a reason to want a human realism audit before any claim generalises beyond the corpus. Product: none. Action: register as an external-validity threat only; no change to H1/H2 | 5/10: accepted venue, causal design and data statement likely, but abstract-only reading, small sample, perception outcome |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. Human decision still open: whether the 20% human audit of manipulation checks (currently `llm_only_manipulation_review`) must include a realism rating of clean variants.

**Offline action (code, not a literature claim).** `eval/corpus_declaration_audit.py` now also fails when the same requirement hash (clean or defective side) appears in more than one record, an exact-duplicate leakage and double-counting path that the pair-integrity and near-clone checks did not cover. Verified: the checked-in 12-record manifest remains consistent; the new test (`test_requirement_hash_shared_between_records_is_flagged`) exercises it. `pytest tests/test_corpus_declaration_audit.py tests/test_prepilot_readiness.py tests/test_literature_matrix_integrity.py` (38 passed). The audit still approves nothing.

## 2026-12-01 entry: requirement tracing across agent rounds (RepoTrace) and evidence-vs-claim observability (Soei)

Search and reading date: 2026-12-01. Two standard web searches (requirement smells and LLM code generation; agent trace provenance and requirement drift). Deduplicated by arXiv ID: 2609.29208, 2606.04990, 2603.00822, 2507.20439, 2606.25550 and 2501.04810 are already in this matrix; 2610.35333 and 2610.39468 were not. 2607.18816 (AgentTrails) was seen only as a title and is not scored. Read: the arXiv abstract pages only; full text was not inspected, so nothing below exceeds the abstracts.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Liu, Cheng, You, Huang, Li, Fang, Cao, Li, [*RepoTrace: Improving Requirement Tracing in Multi-Round Agent Interactions*](https://arxiv.org/abs/2610.35333), arXiv preprint v1, 26 Oct 2026; no venue listed | Why do code agents degrade over many rounds of iterative maintenance? 2,656 trajectories from EvoCode-Bench; a requirement-code correspondence injected into agent context | Abstract names "requirement focus misalignment" as the failure mode and reports mean per-round reward gains (e.g. +19.99 GLM-5.2, +10.22 Claude Code) and 56.78% fewer regression errors. Intervention study, abstract-only reading; baselines and threats unknown | Thesis: adjacent. A multi-round degradation mechanism in the feature-request-evolution setting, not condition loss in a single requirement. Experiment: none; do not add as a baseline. Product: a possible remediation consumer of a loss signal (requirement-to-code mapping) but a different problem from detection. Action: context only | 4/10: preprint, abstract-only, large sample but no method detail |
| Khan and Kumar, [*Soei: Structured Observability of Evidence and Intent for Multi-Agent AI Software Engineering*](https://arxiv.org/abs/2610.39468), arXiv preprint v1, 29 Oct 2026; no venue listed | What do developers need to know after long multi-session agent work, and how often is completion claimed without evidence? Source audit of the Agenttrail tool; 45 real sessions (102,233 records) with a prototype classifier; hash-chained ledger and W3C PROV-aligned graph | Abstract reports 23.4% of editing episodes without a later independent check and 57.8% of to-dos marked complete without proof between edit and completion; classifier blind-audit precision 83.3% and 96.7%; the Soei prototype is evaluated only on the same 45-session corpus | Thesis: adjacent. It separates a claimed completion from evidence, which parallels the T1-T3 claim/evidence lineage, but measures unverified edits, not requirement-condition loss. Experiment: none. Product: supports a "claim vs evidence" ledger as an open-standard-aligned (PROV) design and flags trace-store privacy risks (credential-like strings in 16 sessions). Action: context for the product line; no change to H1/H2 | 4/10: preprint, own-data evaluation, small corpus, abstract-only reading |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code, not a literature claim).** `eval/corpus_declaration_audit.py` now emits a distinct `clean_variant_realism_llm_only` warning when every `clean_variant_realistic` rating comes from an LLM panel, making the open Unterbusch et al. (ICSE 2027) external-validity decision visible in the audit output instead of only in the matrix. It is a warning, not a discrepancy; the audit still approves nothing. Verified: `pytest tests/test_corpus_declaration_audit.py tests/test_prepilot_readiness.py tests/test_literature_matrix_integrity.py` (39 passed).

## 2026-12-02 search log (no new scored source) and an audit correction

Search date: 2026-12-02. Two standard web searches (smelly requirements and LLM acceptance-criteria generation; agent trajectory provenance and requirement loss). Deduplicated: arXiv 2501.04810, 2609.29208, 2608.21298, 2606.25550, 2604.11641 and 2609.10416 are already in this matrix. Seen only as titles or snippets and not scored: ActHook (arXiv 2602.18700) and TRACE (arXiv 2607.08400), both trajectory watermarking for ownership; arXiv 2601.17406 (MSR '26 behavioral fingerprints of agent-authored pull requests). All three are adjacent to provenance but address authorship/misuse rather than loss of requirement conditions, so nothing is scored and nothing changes. The search tool again found no paper measuring how smelly input requirements change the quality of LLM-generated acceptance criteria, which is the gap H1 targets (a search result, not a proof of absence).

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code correction, not a literature claim).** `eval/corpus_declaration_audit.py` emitted the `clean_variant_realism_llm_only` warning twice because a merge left a duplicated block. The duplicate was removed and `test_llm_only_clean_variant_realism_is_a_distinct_warning` now asserts the warning appears exactly once. The audit still approves nothing.

## 2026-12-03 entry: validation workflow for AI-generated acceptance criteria (VeriFAI 2026) and trajectories as QA evidence (ICSE 2027 AMPLIFY submission)

Search and reading date: 2026-12-03. Two standard web searches (smelly requirements and LLM acceptance-criteria generation; agent trajectory provenance and requirement violation). Deduplicated by arXiv ID: 2501.04810, 2606.25550, 2607.01980, 2603.23806, 2605.17169, 2605.27690 and 2512.02393 are already in this matrix. Seen only as a title and not scored: DeepQuali (arXiv 2602.08887, LLM assessment of user-story quality), adjacent to the already-scored user-story quality work. Read: the arXiv abstract pages only; full text was not inspected, so nothing below exceeds the abstracts.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Abbasi, Ihantola, Mikkonen, Mäkitalo, [*Validating Multi-Model AI-Generated Acceptance Criteria in Requirements Engineering*](https://arxiv.org/abs/2611.32374), arXiv v1, 24 Nov 2026; accepted at VeriFAI 2026 (Springer LNCS), proceedings forthcoming | How can generated acceptance criteria be validated rather than trusted? Prototype combining RAG, several LLMs and a human-in-the-loop review step that logs outputs, edits, retrieval settings and final criteria | The authors state they do not claim better generation accuracy; the contribution is an inspectable validation process. No dataset, participants, quantitative results or limitations section are available in the abstract page. Peer-review acceptance, but a tool/workflow proposal without empirical evidence | Thesis: adjacent context only; it supports treating criteria generation as something to validate, but offers no measure of lost conditions. Experiment: none. Product: the logged decision trail (model outputs, edits, final set) is a comparable review-workflow pattern for a future triage tool, to be differentiated by constraint-level loss attribution. Action: record only; no protocol change | 4/10: accepted venue and clear scope, but no data, method detail or evaluation to replicate |
| Ullrich, Siebert, Kläs, Trendowicz, Jedlitschka, [*Agent Trajectories as Evidence for Software Quality Assurance*](https://arxiv.org/abs/2611.22323), arXiv v1, 17 Nov 2026; 3-page vision paper submitted to the ICSE 2027 AMPLIFY workshop, not peer-reviewed | Can observable agent trajectories plus specifications serve as evidence to prioritize consequential decisions for review? Position paper citing industrial experience; no pipeline or evaluation described | Authors state that trajectories alone do not show decisions are justified, outcomes acceptable or fixes effective. No experiments, cases or numbers. Preprint, position only | Thesis: independent statement that trace evidence needs a specification/requirement link, consistent with, but not evidence for, the T1-T3 provenance hypothesis. Experiment: none. Product: supports the framing that trace monitoring alone is insufficient. Action: record only | 3/10: preprint, three pages, no data or method; useful only as a positioning reference and must not support any scientific claim |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. Neither source measures requirement-condition loss; no tension with a current decision.

**Offline action (test, not a literature claim).** The matrix header `Last updated` had stayed at 2026-11-29 while entries through 2026-12-02 were added. `tests/test_literature_matrix_integrity.py::test_last_updated_header_is_not_older_than_newest_entry` now fails whenever the header is older than the newest dated section; it failed before the header was corrected to 2026-12-03 and passes after.

## 2026-12-04 search log (no new scored source; abstract-level only)

Search date: 2026-12-04. Two standard web searches (requirement smells and LLM-generated tests; agent-trajectory provenance and requirement violation). Deduplicated by arXiv ID: 2501.04810, 2609.29208, 2602.17037, 2603.00822 and 2606.07889 are already in this matrix. Candidates not yet in the matrix, read at abstract level only and therefore **not scored** (policy: scoring requires method and limitations):

- Tang et al., *How Coding Agents Fail Their Users* (arXiv 2605.29442, v2 31 Aug 2026; preprint, no venue listed). 20,574 real IDE/CLI sessions from 1,639 repositories; failures detected through developer pushback and annotated by form, cause, cost and resolution; seven misalignment forms; constraint violations and inaccurate self-reporting grow as a share of failures. Pushback-based detection is blind to failures developers never notice, so it cannot estimate a loss rate for requirement conditions. Possible product-context source (who suffers the problem); pending a full-text read of method and annotation reliability. **Resolved 2026-12-05:** scored in the 2026-12-05 table below.
- Li et al., *Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted* (arXiv 2605.10481, preprint, position paper, no experiments). Frames "constraint drift" across memory, delegation and tool use. Adjacent vocabulary only; no data; not evidence for any claim.
- Seen only as titles, not read: arXiv 2608.17718 (drift-onset annotation in long-horizon trajectories) and arXiv 2603.03456 (asymmetric goal drift).

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision.

**Offline action (test, not a literature claim).** `test_every_recent_dated_section_declares_decision_impact` now requires each dated section from 2026-11-26 on to state its decision impact; it failed on the 2026-11-29 StepShield section, which now carries the statement.

## 2026-12-05 entry: Tang et al., How Coding Agents Fail Their Users (promoted from abstract-level to scored)

Search and reading date: 2026-12-05. The 2026-12-04 log listed this preprint as read at abstract level only and not scored. The full text (arXiv HTML, first ~100k of ~110k characters; the last ~9.5k characters were not read) was read today: research questions, dataset, annotation method, taxonomy, results and the authors' stated limitations. No new web search was run; Tang et al. is the only source handled today.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Tang, Chen, Xu, Shi, McMillan, Li, Huang, Dong, [*How Coding Agents Fail Their Users*](https://arxiv.org/abs/2605.29442), arXiv preprint v2, Aug 2026; no venue listed, not peer-reviewed | Which forms, causes, outcomes and resolutions of agent-developer misalignment occur in real use? 20,574 IDE/CLI sessions from 1,639 repositories (SpecStory and SWE-chat); an LLM extractor plus an LLM filter kept 16,118 of 29,896 candidate episodes; taxonomy built by two researchers; an LLM judge labelled all episodes | Developer Constraint Violation is the most common symptom (38.33%), Inaccurate Self-Reporting 22.58%; 90.50% of episodes cost only effort or trust. Cause "Cannot Determine" covers 26.85% because chat logs lack project state. Human checks: precision 0.93 on 200 records, recall 1.77/2.00 on 30 sessions, inter-rater agreement 0.78 as exact-match percent agreement (not kappa) on 100 records, LLM judge accuracy 0.82. Limits stated by the authors: opt-in early-adopter sample, only pushback-visible failures (silent loss is missing), IDE/CLI and time trends confounded with model and task mix, cause labels weakest | Thesis: observational evidence that constraint violation is a frequent real failure form, which motivates the problem but does not test H1 or H2. Detection by developer pushback is the opposite of our design: it observes only failures someone noticed, whereas T1-T3 provenance targets losses before T4 is inspected. The 26.85% undeterminable causes support, as motivation only, the claim that artifacts without trajectory state cannot attribute loss. Experiment: a reminder that LLM-judged labels need a human-adjudicated subset and chance-corrected agreement; our label plane already uses blind human labels and Krippendorff alpha (`label_plane/irr.py`), so no change. Product: shows user demand for constraint-violation and self-report auditing; not validation of the product. Action: none on frozen material; cite as motivating context only | 6 |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. The source does not measure requirement-condition loss and contradicts no current decision. Credibility 6/10: large and transparent (replication package) but a non-peer-reviewed preprint, an LLM-labelled corpus, a self-selected sample and no chance-corrected agreement.

**Offline action (test, not a literature claim).** `test_credibility_scores_are_between_zero_and_ten` now rejects any scored matrix row whose final credibility cell is outside 0-10.

## 2026-12-06 search log (no new scored source)

Search date: 2026-12-06. One standard web search (requirement-quality defects, LLM agents, downstream code generation and acceptance criteria) and one abstract-page fetch. Every result was already handled: arXiv 2609.29208, 2501.04810, 2606.25550, 2507.20439, 2511.17762 and Onagh and Nayebi (2611.20195) are in this matrix. No source was newly read or scored. The fetch of 2611.20195 returned abstract-level information only and gave an unreconciled venue statement (abstract page text suggests ICSE 2026 for a November 2026 submission); the existing entry's venue label should be checked against the source before it is quoted in thesis text.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision.

**Offline action (test, not a literature claim).** `eval/corpus_declaration_audit.py` now emits two descriptive warnings, `few_projects` (fewer than 10 project clusters; an advisory heuristic, not a power calculation) and `single_defect_family` (all records share one defect family). The checked-in 12-record, 6-project, single-family pre-pilot corpus triggers both; neither changes `consistent` or approves anything. Tests: `tests/test_corpus_declaration_audit.py`.

## 2026-12-07 entry: executable-contract audit of agent benchmarks and many-trace violation detection (two preprints, partially read)

Search and reading date: 2026-12-07. Two standard web searches (requirement smells and LLM acceptance-criteria generation; agent-trace provenance and early warning). Deduplicated by arXiv ID: 2607.01980, 2608.21298, 2606.04990, 2603.23806, 2607.18816, 2611.07772, 2508.20744 and 2602.08887 are already in this matrix; the PDF of 2607.01980 could not be text-extracted today and nothing new was derived from it. Two sources were not yet in the matrix and were read through arXiv HTML: the first ~100k characters of 2604.11806 (appendix D.5 onward unread) and the full text of 2609.37315 as rendered (figures, artifact repository and Table VII not inspectable). No search result studied the effect of input requirement smells on LLM-generated acceptance criteria; this gap is a negative search result, not evidence of absence.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Bellibatlu, Wang, Zhang, [*Do Agent Benchmarks Do What They Say? An Executable-Contract Audit of Tool-Using Agent Environments*](https://arxiv.org/abs/2609.37315), arXiv preprint v1, Sep 2026; no venue listed, not peer-reviewed | Do tools in agent benchmarks behave as their advertised interfaces say? Four benchmarks (MedAgentBench, tau2-bench, AgentDojo, MM-ToolSandbox); 34 mutating tools in the anchor audit. Advertised surfaces become YAML contracts (preconditions, effects, frame clauses, success signals, each citing source text); a static plus dynamic checker returns CONFORMS/VIOLATES/UNTESTABLE per clause. | 8 confirmed defect instances in 7 benchmark-class cells; tau2-bench telecom has a commented-out precondition that the shipped evaluator rewards (1,120 constructed paths; existence result, not a frequency). Checker: 0 false positives in 25 flags on injected defects, 2 of 5 negative controls flagged, low closed-world recall (CONFORMS does not establish conformance). Benchmarks were chosen partly because of known defects; gold trajectories replayed instead of agent runs; one author wrote the extractor and the second reading was a same-family model | Thesis: no change. Experiment: supports keeping our oracle/evaluator qualification separate from agent behavior (the tau2 path already in this repository should be treated as tool-layer-unaudited by this paper's standard); clause-cites-source-text is a useful rubric discipline for constraint_id records. Product: contract-from-source-text is an adjacent pattern. Action: record only; no code change. | 5/10: transparent method and artifacts, but a single-group preprint with admitted low recall and selection by known defects |
| Stein, Brown, Hassani, Naik, Wong, [*Detecting Safety Violations Across Many Agent Traces*](https://arxiv.org/abs/2604.11806), arXiv preprint v1, 13 Apr 2026; no venue listed, not peer-reviewed | Can an auditor find violations whose evidence is spread over several traces ("witness sets")? Eight corpora (five labelled: 50-200 cases each; four real-world benchmark corpora hand-confirmed). Meerkat embeds and clusters traces, then an agent searches for witness sets; four LLMs tested. | Mixed: at 20x background Cyber trace-level AP 0.837 vs 0.632 for the best baseline, but at 100x the naive agent wins (0.456 vs 0.098); on TRACE it is comparable to or below a per-trace monitor. Adaptive prefix attack drops AP 0.10 to 0.01 on 10 cases. Labelled corpora are synthetic; real-world findings lack exhaustive labels; post-hoc auditing, not real-time; sensitive to model and reasoning effort | Thesis: none; it targets safety hyperproperties, not requirement-condition loss. Experiment: reinforces that a per-trace baseline must stay in the comparison and that cross-run aggregation can lose to simple monitors; no change to B0/B3. Product: cross-session constraint erosion is a possible later feature, unvalidated. Action: record only. | 5/10: clear method and many corpora, but a preprint with inconsistent gains across models and settings, and an unread appendix |

Venue check (carried from 2026-12-06): arXiv metadata for Onagh and Nayebi (2611.20195) lists "Accepted to ICSE 2026" and journal reference ICSE 2026 for a 15 November 2026 v1. The inconsistency remains unresolved from the available sources; the existing row keeps its "unverified" qualifier, and the venue must not be quoted in thesis text until checked against the ICSE programme.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision.

**Offline action (test, not a literature claim).** `test_arxiv_rows_state_their_evidence_status` now requires every scored row whose source is an arXiv link (without a DOI) to state its status (preprint, peer-reviewed, accepted, report, or a named venue/track). It passes on all 3 rows that name a venue only.

## 2026-12-08 search log (no new scored source; two abstract-level candidates)

Search date: 2026-12-08. Two standard web searches (requirement smells, acceptance criteria and code generation; agent-trajectory requirement violation and early detection) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2611.32374, 2604.21505, 2606.07889, 2604.11641, 2605.08715 and 2501.04810 are already in this matrix. Two candidates are not yet in the matrix and were read at abstract level only, so they are **not scored** (policy: scoring requires method and limitations):

- Feng, Zhang, Liu, Li, *Safe Actions Alone Do Not Ensure Safe Agents: Identifying Unfulfilled Obligations with Guard Models* (arXiv 2610.11773, v4 3 Nov 2026; preprint, no venue listed). ObligationBench: 240 expert-validated coding/terminal trajectories; 14 models evaluated; best model 48.97% recall and 10.00% exact match, the authors' ObligationGuard (trained on 40,000 synthetic examples) 57.52% recall and 21.67% exact match. Reported: 56.92% of GLM-5.3 trajectories in a preliminary safety-benchmark study contained unfulfilled obligations versus 30.00% with forbidden actions. This is the closest vocabulary match so far to "omission of a required action", but its obligations are safety-critical actions, not testable requirement conditions, and the abstract page states no limitations. Candidate for a full-text read (annotation protocol, expert agreement, train/test separation of synthetic data) before any entry. **Resolved 2026-12-09:** read through the arXiv HTML page and scored in the 2026-12-09 section below.
- Trong et al., *SWE-MISBEHAVIOR* (arXiv 2610.18206, v1 13 Oct 2026; preprint, no venue listed). 7.4K human-in-the-loop synthesized samples, 11 misbehaviours across code, file and system layers; reported mitigation CODE-KIT. Boundary violations (doing what was not asked), not omission of requirement conditions; adjacent context only.
- Seen only in result lists, not opened: arXiv 2610.28989 (AgentPolicyForge) and 2610.37434 (FeatureArc).

Drive check: the "Proposta de Mestrado" document (modified 2026-10-28) shows no change since the last review; the thesis documents were not edited today.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision; the abstract-level candidates must not support any claim.

**Offline action (test, not a literature claim).** `test_dated_sections_state_their_search_date` now requires every dated section from 2026-11-26 on to carry its own date in its opening text, so a stale or copy-pasted log cannot pass the header check.

## 2026-12-09 entry: unfulfilled-obligation detection in agent trajectories (one preprint, read through arXiv HTML)

Search and reading date: 2026-12-09. This run resolved the pending 2026-12-08 candidate rather than opening a new search; Drive "Proposta de Mestrado" metadata (modified 2026-10-28) is unchanged. The arXiv HTML page was read for construction, annotation, metrics, training and stated limitations; figures and appendices were not inspected.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Feng, Zhang, Liu, Li, [*Safe Actions Alone Do Not Ensure Safe Agents: Identifying Unfulfilled Obligations with Guard Models*](https://arxiv.org/abs/2610.11773), arXiv preprint v4, Nov 2026; no venue listed, not peer-reviewed | Can a model detect required safety-critical actions an agent never performed ("obligations")? ObligationBench: 240 instances (120 positive, 120 negative) from SWE-Bench Pro, FeatureBench and Terminal-Bench 2.0; 5,684 valid trajectories were pre-annotated by an LLM, two engineers reviewed independently, disagreements discussed and ambiguous cases dropped. 14 existing models vs ObligationGuard (Qwen3-8B fine-tuned on 40,000 synthetic trajectories). Recall and exact match are scored by an LLM semantic judge | Best existing recall 48.97%, best exact match 10.00%; ObligationGuard 57.52% / 21.67%. Pre-adjudication human agreement 82.2% as percent agreement (no kappa); LLM-judge check 95.0% on 400 pairs. Obligations come from safety guidance (e.g. OWASP), not user requirements. Limits: LLM pre-annotation can bias the label set, ambiguous cases were discarded (selection), synthetic templates fix the obligation set before generation, the page does not state how training data were separated from the benchmark, and scoring uses an LLM judge | Thesis: shows that detecting an unperformed required action from a trajectory is hard even for strong models, which is consistent with, but not evidence for, H2; it is post-hoc detection at termination, whereas H2 asks for T1-T3 warning before T4. Experiment: (1) the obligation set is fixed before generation in training data, the same circularity our feature/label separation prevents; (2) LLM-matched recall must stay outside confirmatory labels; (3) discarding ambiguous cases would bias our label plane, so ambiguous or disputed items must be reported as a category. Product: a guard-model comparator class for later positioning. Action: record only; no change to frozen material | 5/10: transparent construction and many baselines, but a preprint with LLM pre-annotation, dropped ambiguous cases, percent-agreement only and an unstated train/benchmark separation |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. The source's obligations are not user-specified testable conditions, so it contradicts no current decision.

**Offline action (test, not a literature claim).** `test_resolved_pending_candidates_are_scored_and_scored_ones_are_marked_resolved` requires that an arXiv ID listed in a "not scored" log bullet is either still unscored or the bullet says "Resolved", so a stale pending list cannot contradict the scored table.

## 2026-12-10 search log (no new scored source) and a timeline check

Search date: 2026-12-10. Two standard web searches (omission of requirements in LLM code generation and acceptance criteria; agent-trajectory early warning and requirement/policy violation) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2608.01000, 2609.03230, 2607.18886, 2602.02896, 2605.06455, 2605.27690 and 2605.08715 are already in this matrix and were not re-scored; the two re-fetched abstracts (2608.01000, 2609.03230) added no information beyond the existing entries. No new candidate was opened.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is unchanged. New files dated 2026-12-09 exist (editorial PDF/PPTX versions of the thesis presentation and two skill-experiment decks); they are read-only for this connector and were not compared against the proposal today.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. Timeline concern recorded as row 12 of the pending-decisions register: ISSTA 2027 dates (2027-01-08 abstract, 2027-01-11 paper; aggregator-sourced, unconfirmed against the official call) are about four weeks away while the pre-pilot readiness gate still returns no_go with 23 blockers. Human decision required.

**Offline action (test, not a literature claim).** `test_register_records_timeline_concern_with_unverified_dates` requires the register to keep the ISSTA dates, the "not confirmed against the official call" caveat and a row 12 decision.

## 2026-12-11 search log (no new scored source) and ISSTA date confirmation

Search date: 2026-12-11. Two standard web searches (requirement smells and LLM code generation; agent-trajectory provenance and early detection), two arXiv fetches and one conference-site fetch. Deduplicated: arXiv 2609.29208 (Villamizar et al., PROFES 2026; already scored), 2501.04810, 2611.07772, 2606.25550 and 2604.11641 are already in this matrix and were re-read only for confirmation, with no change to their rows. TrajMark (2609.10416), ActHook (2602.18700), TRACE (2607.08400) and 2606.16988 concern trajectory ownership/watermarking or agent fingerprinting, not requirement-condition loss; seen only in result lists, not opened, not scored.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is unchanged; no thesis file other than the read-only 2026-12-09 editorial exports changed since the last review.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. The ISSTA 2027 timeline concern (decision 12) now rests on the official conference site, which lists the mandatory abstract on 2027-01-08 and the full paper on 2027-01-11; the concern itself is unchanged (readiness gate still no_go with 23 blockers). The track's call-for-papers text was not read, so page limits and artifact policy remain unchecked. Human decision still required.

**Offline action (test, not a literature claim).** `test_register_records_timeline_concern_with_confirmed_dates` replaces the earlier "unverified dates" assertion: the register must state the dates are confirmed on the conference site and that the call-for-papers page was not retrievable.

## 2026-12-12 search log (no new scored source) and an envelope-calculator hardening

Search date: 2026-12-12. One standard web search (requirement quality defects and constraint loss in LLM code generation) and one arXiv abstract-page fetch. Deduplicated: arXiv 2611.20195 (Onagh and Nayebi, specification explicitness), 2609.29208, 2507.20439, 2501.04810 and 2606.25550 are already in this matrix and were not re-scored; arXiv 2407.06153 (a code-generation error taxonomy, not about requirement quality) was seen in results and is not scored. No source found that tracks requirement or constraint loss across agent pipelines.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is unchanged and read-only for this connector (canEdit false); no edit was attempted.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `eval.prepilot_envelope` accepted NaN/inf assumptions and a boolean `design.episode_count`, and did not validate `duplicate_subset_fraction` or `contingency_fraction`, so a malformed plan could yield a NaN budget block (the class of defect fixed for the readiness gate in #256). It now rejects non-finite assumptions and malformed plan fields; `test_non_finite_assumptions_are_rejected` and `test_malformed_plan_design_fields_are_rejected` fail without the change. The readiness gate remains `no_go` with 23 blockers.

## 2026-12-13 search log (no new scored source) and a blocker owner map

Search date: 2026-12-13. Two standard web searches (requirement ambiguity/underspecification in LLM agents; acceptance-criteria generation and lost testable conditions). Deduplicated: Quattrocchi et al. (arXiv 2507.15157, IEEE TSE 2026), ReqGenX (ESEM 2026) and 2508.06888 are already in this matrix. Ambig-SWE (arXiv 2502.13069, ICLR 2026), ClarifyCoder (2504.16331) and SpecFix (2505.07270) concern clarification/repair of ambiguous prompts; seen in result lists only, not opened and not scored. The ReqGenX PDF could not be text-extracted today, so its row is unchanged. No source found that tracks requirement or condition loss across agent pipelines.

Drive check: no file matching "Mestrado" was modified after 2026-12-10; "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (documentation and test, not a literature claim).** `docs/preregistration/2026-12-13-prepilot-blocker-owner-map.md` assigns an owner and next action to each of the 23 readiness blockers; `test_owner_map_lists_exactly_the_current_blockers` fails if the gate's blocker set and the map diverge. The gate remains `no_go`.

## 2026-12-14 search log (no new scored source) and an assumptions template

Search date: 2026-12-14. Two standard web searches (requirement smells and LLM code generation; agent-trajectory provenance and early warning). Deduplicated: arXiv 2609.29208, 2501.04810, 2606.25550, 2507.20439, 2603.00822, 2606.07889, 2609.10416, 2607.06184, 2605.17169 and 2603.23806 are already in this matrix and were not re-scored; arXiv 2610.37434 (FeatureArc) is already referenced and unchanged. arXiv 2412.18989 and 2510.03029 concern code smells in generated code, not requirement quality; seen in result lists only, not opened and not scored. AgentProvenance (pkg.go.dev) is a software package, product context only, not evidence. No source found that tracks requirement or condition loss across agent pipelines.

Drive check: no file matching "Mestrado" was modified after 2026-12-10; "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (template and test, not a literature claim).** `data/prepilot/envelope-assumptions.template.json` lists the five assumptions `eval.prepilot_envelope` requires, all `null`; `test_assumptions_template_lists_every_required_key_and_yields_no_estimate` fails if the template drifts from `REQUIRED` or if an unfilled template ever yields a budget. This prepares the two budget/effort blockers but clears none: the values and the approval remain human acts.

## 2026-12-15 search log (no new scored source) and a duplicate-selection audit hardening

Search date: 2026-12-15. Two standard web searches (requirement omission in LLM/agent code generation; OpenTelemetry GenAI semantic conventions for agents) and two fetches (arXiv abstract page 2607.18886; the OpenTelemetry `semantic-conventions-genai` agent-spans page). Deduplicated: arXiv 2607.18886 (TraceDev, ISSTA 2026 per its arXiv page), 2511.04064, 2604.21505, 2602.02896 and 2505.13360 are already in this matrix and were not re-scored. The OpenTelemetry GenAI agent spans (`invoke_agent`, `invoke_workflow`, `plan`) remain at Development status and define no requirement or goal attributes; this is standards context for implementation decisions, not scientific evidence, and changes nothing in the interoperability notes. No source found that tracks requirement or condition loss across agent pipelines.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted. The document still reports the 2026-10-28 decisions (QP4 as dissertation axis, H2 retained, ISSTA 2027 target); no newer Drive change was seen.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and test, not a literature claim).** `eval.duplicate_selection_audit.audit_selection` raised `TypeError`/`AttributeError` on a non-object manifest, non-list or non-string item ids, or non-string `duplicate_item_ids` entries, instead of returning an error report (the same defect class fixed for the readiness gate and the envelope calculator). It now reports these as errors; `test_malformed_inputs_are_reported_not_raised` fails without the change. This hardens the audit that supports the blocker `duplicate subset is not selected outcome-blind` but clears nothing: the frozen corpus, the seed record and the human flag remain open. The readiness gate stays `no_go` with 23 blockers.

## 2026-12-16 entry: Tracekit, request-versus-action auditing (one preprint, abstract page only)

Search and reading date: 2026-12-16. Three standard web searches (requirement smells and acceptance-criteria generation; agent-trace provenance and early detection of constraint loss) and one arXiv abstract-page fetch. Deduplicated by arXiv ID: 2611.32374, 2607.01980, 2608.21298, 2604.11641, 2606.04990, 2607.18816 and 2606.16988 are already in this matrix and were not re-scored. Only the abstract page of Tracekit was read; the 40-page body, its limitations section and its corpora were not inspected. Drive: no file matching "Mestrado" was modified after 2026-12-10; "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Ghosh, [*Tracekit: Tamper-Evident Intent-Reasoning-Action Auditing for AI Agents*](https://arxiv.org/abs/2609.35659), arXiv preprint v2, 21 Oct 2026; single author (Cygnux Labs), no venue listed, not peer-reviewed | Can agent logs be made third-party verifiable, and can an audit compare what the user asked, what the model said and what it did? Open-source tool (MIT): an out-of-agent signer checks each tool call against a policy, signs records (Ed25519, per-run hash chain, RFC 6962 Merkle tree), and records the user request and model statements before each call; replay attributes an action to an input. 21 experiments on the authors' own corpora | Reported: 6 of 8 tamper classes detected by the signed log alone; 570 of 570 harmful calls stopped by policy rules written with knowledge of those calls, but 211 of 420 (50.2%) when written blind; a failed test claimed as passing found in 86% of held-out sessions with 5 false findings in 1,812 honest calls; replay named the planted cause in 6 of 6 runs. Limits (inferred from the abstract): self-built corpora and seeded discrepancies, no independent replication, the signer guarantee fails in dev mode, rules are described by the author as a tripwire | Thesis: the request-versus-action comparison is adjacent to, but not the same as, loss of a testable condition across T1-T3; it concerns tamper evidence and tool-call policy, not requirement-condition provenance. Experiment: the 570/570 versus 211/420 gap is a published instance of the circularity our feature/label separation prevents: a rule set written after seeing the outcomes looks perfect; any constraint list or alert rule in B0/B3 must be frozen before outcomes are read. Product: a tamper-evident log layer to integrate with, not a competitor on semantic requirement loss. Action: context only; no change to frozen material | 4/10: open code and several seeded checks, but a single-author preprint read at abstract level, evaluated on self-built corpora with no replication |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. The paper contradicts no current decision and is not evidence for or against H2.

**Offline action (code and test, not a literature claim).** `eval.corpus_declaration_audit.audit_corpus_declarations` raised `AttributeError` when the launch plan or manifest was not a JSON object (the defect class already fixed for the readiness gate, the envelope calculator and the duplicate-selection audit). It now reports `launch plan is not a JSON object` / `corpus manifest is not a JSON object` as discrepancies; `test_non_object_inputs_are_reported_not_raised` fails without the change. This clears no blocker: the frozen corpus, rubric, annotators and two qualified providers remain open and the readiness gate stays `no_go`.

## 2026-12-17 search log (no new scored source) and a blinding-audit hardening

Search date: 2026-12-17. Two standard web searches (requirement omission and acceptance criteria in LLM code generation; coding-agent trajectory early warning and requirement violation). Deduplicated by arXiv ID: 2507.20439, 2505.13360, 2602.02896, 2604.11641, 2603.00822, 2606.07889, 2605.27690 and 2601.22136 (StepShield) are already in this matrix and were not re-scored; 2507.07548 (developer practices in LLM-assisted requirements-to-code) and 2503.20197 (code robustness preliminary study) were seen in result lists only, not opened and not scored. No source found that traces a lost requirement condition back to its source step.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted and no newer change to the thesis documents was seen (the 2026-12-09 editorial PDF/PPTX exports remain uncompared). Pull requests #266-#281 are stacked, open and unmerged; main still ends at 2026-10-25, so this branch stacks on #281.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `eval.blinding_audit.audit_packets` coerced `item_id` with `str()`, so a `null` id became the valid-looking id `"None"` (two null ids were reported as duplicates rather than missing) and `5` and `"5"` collided; and the CLI raised a traceback on unreadable or invalid JSON instead of failing closed. Non-string ids are now errors, null/blank ids are reported as missing, and the CLI exits 1 with an error report. `test_non_string_item_ids_are_errors_not_coerced` and `test_cli_reports_unreadable_packets_instead_of_raising` fail without the change. This hardens the check behind the blocker `annotation blinding has not been verified` but clears nothing: built packets, the frozen rubric and annotators remain open, and the readiness gate stays `no_go` with 23 blockers.

## 2026-12-18 search log (no new scored source) and a calibration-input hardening

Search date: 2026-12-18. Two standard web searches (requirement smells and LLM acceptance-criteria generation; provenance traces and requirement-loss detection in agents). Deduplicated by arXiv ID: 2609.29208 (Villamizar et al., PROFES 2026), 2606.25550, 2607.01980, 2611.07772, 2508.20744 and 2607.01236 are already in this matrix and were not re-scored; the abstract page of 2609.29208 was re-read and adds nothing beyond the existing entry. No source found that combines requirement smells, acceptance-criteria generation and temporal provenance.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted. Pull requests #266-#282 remain stacked, open and unmerged; this branch stacks on #282.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `eval.calibration` validated only that labels were binary. A NaN score silently compared `False` against every threshold (counted as a negative prediction), an infinite or boolean score was accepted, and `evaluate_threshold` accepted a NaN threshold and reported zero alerts. These are the inputs behind the calibration-only threshold and the PR-AUC/FPR/recall reporting of H2. `fit_threshold`, `select_family` and `evaluate_threshold` now raise `CalibrationError` for non-finite, boolean or non-numeric scores and for a non-finite threshold; finite inputs behave as before (`tests/test_calibration_nonfinite.py`, 10 of the 11 new cases fail without the change; the remaining case pins unchanged behaviour). This clears no blocker: the frozen corpus, rubric, annotators and two qualified providers remain open and the readiness gate stays `no_go`.

## 2026-12-19 search log (no new scored source) and a ranking-metric input hardening

Search date: 2026-12-19. Two standard web searches (requirement smells and LLM acceptance-criteria generation; provenance traces and requirement-loss detection in coding agents). Deduplicated by arXiv ID: 2501.04810, 2606.25550, 2609.29208, 2611.07772, 2605.06445, 2603.00822 and 2603.03456 are already in this matrix and were not re-scored; 2603.17104 appeared only as a search-result link and was not read. No December 2026 source matching the provenance/early-detection query was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted and no newer change to the thesis documents was seen (the 2026-12-09 editorial PDF/PPTX exports remain uncompared). Pull requests #266-#283 remain stacked, open and unmerged; this branch stacks on #283.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.metrics.average_precision` (the PR-AUC primitive shared by the confirmatory report and family selection) coerced scores with `float()`, so a boolean or a numeric string such as `"0.5"` was silently accepted as a ranking score. It now rejects boolean, string and `None` scores with `ValueError`, matching the input contract already enforced by `eval.calibration`. Tests: three new parametrized cases in `tests/test_average_precision_contract.py`; this file plus calibration, confirmatory report/analysis and matrix-integrity tests pass (51 passed).

## 2026-12-20 search log (no new scored source) and a paired-inference input hardening

Search date: 2026-12-20. One standard web search (requirement omission, provenance and early detection of requirement loss in coding agents) and one arXiv abstract-page fetch. Deduplicated by arXiv ID: 2607.18886 (TraceDev, ISSTA 2026), 2511.04064, 2507.20439 and 2603.00822 are already in this matrix and were not re-scored; arXiv 2610.01664 (LLM-generated-code detector obsolescence) appeared in the results but is off-topic for requirement loss and was not read. Two practitioner posts (DEV Community) surfaced and are product-intelligence only, not scientific evidence. No new December 2026 source matching the provenance/early-detection query was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) remains read-only for this connector (canEdit false); no edit was attempted. Newer files seen: the 2026-12-09 editorial PDF/PPTX exports, still uncompared with the proposal. Pull requests #266-#284 remain stacked, open and unmerged; this branch stacks on #284.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.paired_stats` is the H1a inference path (clustered bootstrap, sign-flip randomization). It coerced inputs with `float()`, so a NaN delta made every randomization comparison false and `paired_permutation_pvalue` returned the smallest attainable p-value (about 0.0002 for 5000 permutations) instead of failing, and an infinite value produced a NaN or infinite interval. `bootstrap_ci`, `clustered_bootstrap_ci` and `paired_permutation_pvalue` now raise `ValueError` for NaN, infinite, boolean, string and `None` values; finite inputs behave as before (`tests/test_paired_stats_finite_inputs.py`, 24 cases plus one unchanged-behaviour case; the 24 rejection cases fail without the change). Targeted suites (paired, superiority, confirmatory, analysis, temporal, h2, bootstrap, matrix integrity) pass: 367 passed, 2 skipped. Pre-existing and unrelated: `tests/test_addressed_comparison_cli.py::test_missing_observations_return_nonzero_without_hiding_report` fails on the parent branch as well (KeyError); not investigated today. This clears no blocker: the frozen corpus, rubric, annotators and two qualified providers remain open and the readiness gate stays `no_go`.

## 2026-12-21 search log (no new scored source) and an annotation-overlap disclosure

Search date: 2026-12-21. Two standard web searches (requirement smells and LLM acceptance-criteria generation; provenance traces and early detection of specification drift in coding agents). Deduplicated by arXiv ID: 2501.04810, 2609.29208, 2606.25550, 2601.01952 and 2603.00822 are already in this matrix or were previously triaged and were not re-scored. The rest of the results were practitioner blog posts (DEV Community, HackerNoon, O'Reilly Radar) used only as product-landscape context, not as scientific evidence. No source combining requirement smells, acceptance-criteria generation and temporal provenance was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) remains read-only for this connector (canEdit false); no edit was attempted. Pull requests #266-#285 remain stacked, open and unmerged; this branch stacks on #285.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.irr.compare_annotations` intersected episode ids silently, so an episode labelled by only one annotator vanished from the agreement sample without any trace. It now also reports `n_only_a`, `n_only_b` and `unmatched_episode_ids` (additive keys; existing keys unchanged). Test: `test_compare_annotations_discloses_episodes_labelled_by_one_annotator`. Verified: `pytest tests/test_irr.py tests/test_pre_experiment_acceptance.py tests/test_literature_matrix_integrity.py` (51 passed; the ARP sibling package had to be installed with `pip install -e ../agent-reliability-protocol`).

## 2026-12-22 entry: process-requirement adherence under prompt removal, and oracle signals in agent tests (two sources)

Search and reading date: 2026-12-22. One standard web search (requirement omission, acceptance criteria and early detection in coding-agent trajectories) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2511.04064, 2606.07889 and 2505.13360 are already in this matrix and were not re-scored; 2605.30314 (SLR-Eval, specification-design benchmark) was triaged from the search snippet only and is not scored. Only the abstract pages of the two scored sources were read; their full methods, limitations sections and replication material were not inspected. Drive: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Ling et al., [*Coding Agents (Don't) Adhere to Process Requirements*](https://arxiv.org/abs/2612.12229), arXiv preprint v1, 8 Dec 2026; no venue listed, not peer-reviewed | Do coding agents follow development-process requirements (for example, reproduce a bug before editing), and does the prompt text control that? 771 process requirements from 51 instruction sources; semantic mutations (removal, reversal); four models in mini-SWE-agent on 100 SWE-bench Pro tasks | Reported: with the original requirements, mean adherence was 38.4-52.5%; after a requirement was removed from the prompt, agents still followed it 28.2-42.4% of the time; reversal lowered adherence to the reversed version. Limits (inferred from the abstract page): preprint v1; the requirements are process instructions, not product behaviour with an executable oracle; the abstract page shows no limitations section | Thesis: an independent published instance of the A-versus-C logic (remove one requirement, measure the downstream effect) and of non-zero adherence after removal, which is the recovery phenomenon H1b targets; it does not concern requirement smells, acceptance criteria or T1-T3 provenance, and it is not evidence for H1/H2. Experiment: after removal a non-trivial share of behaviour persists without instruction, so report the C-arm pass rate (recovery) next to every A-minus-C contrast and keep the no-context memorization probe; do not read C-arm success as evidence that the omitted condition was carried through context. Product: runtime correction of violations is proposed by the authors; any such feature must be separated from semantic requirement-loss diagnosis. Action: no code change today; cite as contextual support for the existing recovery reporting and memorization control | 5/10: transparent method summary and a sizeable task set, but unreviewed v1 preprint, abstract page only, task domain differs from requirement conditions |
| Banik et al., [*All Smoke, No Alarm: Oracle Signals in Agent-Authored Test Code*](https://arxiv.org/abs/2606.18168), arXiv preprint; page states acceptance at the 8th IEEE International Conference on Artificial Intelligence Testing, 2026 (review process not described on the page) | How strong are the oracles in tests that coding agents write? 86,156 test-file patches in 33,596 agent-authored PRs across 2,807 GitHub repositories and five agents; qualitative taxonomy of eight syntactic oracle-signal categories from 384 stratified patches, applied at scale, with a regression adjusted for agent, PR size, repository popularity, task type and language | Reported: 80.2% of test patches carry weak or no explicit oracle signals; adjusted, strong oracles raise merge likelihood (OR 1.28, p < 0.001). Limits (inferred): syntactic taxonomy does not establish semantic adequacy; observational design cannot show causation; GitHub PRs differ from controlled requirement pairs | Thesis: adjacent context for why test existence overstates verification; it does not bear on H1/H2. Experiment: supports keeping browser-oracle qualification controls (authored positive and negative controls) rather than counting generated tests. Product: oracle-strength reporting could be a diagnostic dimension of a future verification product, with no validation here. Action: contextual only; no change | 7/10: accepted at a peer-reviewed conference per the page, very large sample, transparent taxonomy; syntactic measure and observational design limit inference |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. Neither source contradicts a current decision. No Drive artifact was changed.

**Human decision still open (timeline).** The proposal (section 13) records ISSTA 2027 as the target with the mandatory abstract due 8 January 2027, 17 days from this entry. The readiness gate remains `no_go` (frozen corpus, rubric, annotators, two qualified providers and provider authorization are open), so a prospective confirmatory result before that deadline is not supported by the repository state; whether to submit an abstract on exploratory evidence or move to the alternatives recorded in section 13 is a decision for the author and advisor (see decision 12 in the earlier timeline entry).

## 2026-12-23 search log (no new scored source) and an empty-overlap guard in annotation agreement

Search date: 2026-12-23. One standard web search (requirement omission, acceptance criteria and provenance-based early detection in coding agents). Deduplicated by arXiv ID: 2511.04064, 2607.18886, 2505.13360 and 2605.30314 are already in this matrix or were previously triaged and were not re-scored; arXiv 2610.31854 (SWE-Clar), 2611.03551 and 2606.26300 appeared only as search-result snippets and were not read, so they are not scored. No December 2026 source combining requirement smells, acceptance-criteria generation and temporal provenance was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) remains read-only for this connector (canEdit false); no edit was attempted. No thesis artifact in the roots changed since the last entry. Pull requests #258-#287 remain stacked, open and unmerged; this branch stacks on #287.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.irr.compare_annotations` returned `0.0` kappa and agreement when the two annotators shared no `episode_id`, because `percent_agreement` and `cohens_kappa` return 0.0 on empty input; that reads as total disagreement rather than "undefined". It now raises `ValueError`. Test: `test_compare_annotations_rejects_disjoint_episode_sets`. Verified: `pytest tests/test_irr.py tests/test_literature_matrix_integrity.py tests/test_pre_experiment_acceptance.py` (52 passed; the ARP sibling package had to be installed with `pip install -e ../agent-reliability-protocol`).

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (16 days); the readiness gate remains `no_go`. Submitting on exploratory evidence versus the section 13 alternatives is a decision for the author and advisor (decision 12).

## 2026-12-24 search log (no new scored source) and an integer guard on bootstrap replicates

Search date: 2026-12-24. One standard web search (requirement smells, LLM acceptance-criteria generation and provenance in coding agents). Deduplicated by arXiv ID: 2609.29208 (Villamizar et al., PROFES 2026), 2611.32374 (Abbasi et al., VeriFAI 2026) and 2606.25550 (Korn et al.) are already scored in this matrix; their abstract pages were re-fetched only to confirm that nothing changed (no new version or venue status) and they were not re-scored. No source combining requirement smells, acceptance-criteria generation and temporal provenance was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) remains read-only for this connector (canEdit false); no edit was attempted. A search for files modified since that date found only unrelated or editorial export files (a pptx/pdf export of 2026-12-09), not thesis roots. Pull requests #258-#288 remain stacked, open and unmerged; this branch stacks on #288.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.irr.bootstrap_krippendorff_alpha` checked only `n_bootstrap < 1`, so `True` (treated as 1 draw), a float or a string reached `range()` or silently altered the reported draw count. It now requires a positive integer and rejects booleans. Test: `test_bootstrap_rejects_non_integer_replicate_counts`. The frozen hash of `protocol/irr.py` in `docs/thesis/confirmatory-freeze.json` was refreshed (candidate freeze, not a confirmatory freeze). Verified: `pytest tests/test_irr.py tests/test_literature_matrix_integrity.py tests/test_pre_experiment_acceptance.py tests/test_confirmatory_freeze.py` (57 passed; the ARP sibling package had to be installed with `pip install -e ../agent-reliability-protocol`).

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (15 days); the readiness gate remains `no_go`. Submitting on exploratory evidence versus the section 13 alternatives is a decision for the author and advisor (decision 12).

## 2026-12-25 search log (no new scored source) and a positive-integer guard on bootstrap and randomization draws

Search date: 2026-12-25. One standard web search (requirement omission, acceptance criteria, traceability and early detection in LLM code generation). All hits were already in this matrix and were not re-scored: arXiv 2608.01000, 2611.20195, 2604.21505, 2507.20439 and 2505.13360. arXiv 2404.17842 (omitted requirements in LLM-generated SRS) appeared once in the matrix and was left as is. No source combining requirement omission, acceptance-criteria generation and temporal provenance was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is still read-only for this connector (canEdit false); no edit was attempted. No thesis root changed after 2026-10-28; the newest files are the editorial pptx/pdf exports of 2026-12-09. Pull requests #258-#290 remain open and unmerged; this branch stacks on #289.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.paired_stats` coerced draw counts with `max(1, int(n))`, so `n_boot=0` or a negative value silently produced a single draw and a zero-width "interval" for the H1 estimand, and `n_boot=True`, floats or numeric strings were truncated without notice; `bootstrap_ci` raised `IndexError` on zero. All four entry points (`bootstrap_ci`, `clustered_bootstrap_ci`, `paired_permutation_pvalue`, `paired_probability_of_superiority`) now share `_draw_count` and raise `ValueError` for anything but a positive integer. Test: `test_draw_counts_reject_non_positive_or_non_integer_values`. `protocol/paired_stats.py` is not in the confirmatory-freeze hash list, so no freeze refresh was needed. Verified: `pytest tests/test_paired_stats.py tests/test_literature_matrix_integrity.py tests/test_confirmatory_freeze.py tests/test_confirmatory_analysis.py tests/test_confirmatory_power.py` (50 passed).

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (14 days); the readiness gate remains `no_go`. Submitting on exploratory evidence versus the section 13 alternatives is a decision for the author and advisor (decision 12).

## 2026-12-26 search log (no new scored source) and finite/non-empty guards on paired effect helpers

Search date: 2026-12-26. One standard web search (requirement omission, acceptance criteria and early detection along a generation trajectory). All hits were already in this matrix and were not re-scored: arXiv 2505.13360, 2611.20195, 2404.17842, 2507.20439, 2508.12358 and 2611.32374, and the ESEM 2026 Kabadi et al. entry (the LIPIcs PDF was not machine-readable here; nothing in it was re-scored). A Kiro blog post on pre-code requirements analysis is vendor material, product-market context only and not scientific support. No source on omission detection along a generation trajectory (T1-T3) was found.

Drive check: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted. Pull requests #258-#291 remain open and unmerged; this branch stacks on #291.

Decision impact: none on H1/H2, B0/B3, estimands or frozen material.

**Offline action (code and tests, not a literature claim).** `protocol.paired_stats.paired_proportion_diff` accepted NaN, booleans, strings and rates outside [0, 1], and `ordinal_paired_delta` returned 0.0 for zero pairs (indistinguishable from "no effect") and coerced NaN/booleans through `float()`. Both now validate with `_finite`; rates must lie in [0, 1] and an empty pair list raises `ValueError`. Test: `test_proportion_and_ordinal_delta_reject_invalid_inputs`. `protocol/paired_stats.py` is not in the confirmatory-freeze hash list. Verified: `pytest tests/test_paired_stats.py tests/test_thesis_acceptance.py tests/test_confirmatory_freeze.py tests/test_literature_matrix_integrity.py tests/test_confirmatory_analysis.py` (48 passed).

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (13 days); the readiness gate remains `no_go`. Submitting on exploratory evidence versus the section 13 alternatives is a decision for the author and advisor (decision 12).

## 2026-12-27 entry: LTL-based compliance monitoring, safety-drift prediction and trajectory anomaly detection (three preprints)

Search and reading date: 2026-12-27. Two standard web searches (requirement omission and constraint loss in generation; early warning and provenance for agent trajectories) and three arXiv abstract-page fetches. Deduplicated by arXiv ID: 2605.06445, 2604.24712, 2605.27690, 2606.04990, 2606.07054, 2601.22136, 2505.13360, 2507.20439, 2611.20195 and 2404.17842 are already in this matrix and were not re-scored. Only the abstract pages of the three scored sources were read; full methods, labeling procedures and limitations sections were not inspected. Drive: "Proposta de Mestrado" (modified 2026-10-28) is read-only for this connector (canEdit false); no edit was attempted.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Alamdari, Klassen and McIlraith, [*Formal Methods Meet LLMs: Auditing, Monitoring, and Intervention for Compliance of Advanced AI Systems*](https://arxiv.org/abs/2605.16198), arXiv preprint v1, 15 May 2026; no venue listed, not peer-reviewed | Can temporally extended behavioral constraints on black-box LLM agents be audited, monitored and preempted at runtime? Linear Temporal Logic specifications, small-model labelers of propositions, sampling-based predictive monitors and intervening monitors; datasets not named on the abstract page | Reported: LTL monitoring beats LLM-judge baselines at detecting violations; small labelers match or exceed frontier judges; predictive/intervening monitors reduce violation rates while largely preserving task performance; LLM temporal reasoning degrades with event distance, constraint count and proposition count. Limits (inferred): preprint v1, no numbers on the page, constraints are hand-formalized behavioral rules rather than natural-language requirements with a testable-condition oracle | Thesis: the closest formal-methods neighbour of "detect a constraint violation before the end"; it assumes the constraint is already formalized, whereas H1/H2 concern whether provenance T1-T3 reveals loss of a natural-language condition. It is not evidence for H1/H2. Experiment: the finding that judge accuracy degrades with constraint count supports reporting results per constraint_id and stratified by constraints per intent; no design change. Product: a rule-compliance monitor is a separate, formalized-constraint product line; differentiation statement only. Action: contextual; cite in related work on runtime verification if the author wants one | 5/10: transparent affiliation and a plausible method, but unreviewed preprint, no quantified results on the page and a different construct |
| Dhodapkar and Pishori, [*SafetyDrift: Predicting When AI Agents Cross the Line Before They Actually Do*](https://arxiv.org/abs/2603.27148), arXiv preprint, 28 March 2026; page says "sent to COLM" without confirming acceptance | Can violations that emerge from sequences of individually safe actions be predicted early? 357 traces over 40 tasks; absorbing Markov chains over safety states, finite-horizon absorption probabilities; keyword and per-step LLM-judge baselines | Reported: 94.7% of violations detected with 3.7 steps of advance warning; keyword baseline 44.7% detection at 55.9% false-positive rate, per-step judge 52.6% at 38.2%; risk is strongly task-dependent (above 85% within five steps in communication tasks, below 5% in technical tasks). Limits (inferred): small, author-built trace set, unclear labeling, the state design drives the "eventual violation" result, detection reported without PR-AUC or calibration | Thesis: shows that compounding, step-wise loss can be forecast, supporting the premise that an early-warning signal before T4 is a meaningful estimand; the domain is safety violations, not requirement conditions. Experiment: its reporting of lead time (steps of warning) together with false-positive rate matches the repository's alert-timing-by-label control; keep reporting FPR and timing next to PR-AUC, and do not adopt a Markov-state model as a baseline without author decision. Product: lead-time framing is a candidate operational metric. Action: contextual only; no change | 4/10: unreviewed preprint with a small self-constructed dataset and unclear labels, but concrete baselines and numbers |
| Liu et al., [*TrajAD: Trajectory Anomaly Detection for Trustworthy LLM Agents*](https://arxiv.org/abs/2602.06443), arXiv preprint v1, 6 February 2026; no venue listed, not peer-reviewed | Can intermediate agent steps be audited and the faulty step localized to enable rollback-and-retry? TrajBench built by perturb-and-complete; a verifier trained with fine-grained process supervision; sizes and labeling not on the page | Reported qualitatively: zero-shot general LLMs struggle to detect and localize procedural anomalies; the trained verifier outperforms baselines. Limits (inferred): synthetic perturbations may not resemble natural failures, no metrics visible, possible benchmark-specific training | Thesis: another instance of step-level localization; synthetic perturbation corresponds to the repository's controlled clean/defective pairs, not to natural loss. Experiment: a reminder that perturb-and-complete data can leak generator artifacts, which the existing near-clone and pair-integrity audits address; no change. Product: error localization for rollback is a possible workflow; not validated here. Action: contextual only | 3/10: unreviewed preprint, abstract only, no visible metrics or data description |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision. No Drive artifact was changed. No source on omission detection along a natural-language-requirement generation trajectory (T1-T3) was found.

**Offline action (code and tests, not a literature claim).** `eval.analysis_report.build_analysis_report` passed a single intent cluster to `clustered_bootstrap_ci`, which resamples that cluster to itself and reports a zero-width interval (or `(0.0, 0.0)` for none) as `H1.ordinal_delta.ci95`, although the sibling code in `protocol.paired_stats.summarize_binary_pairs` and `label_plane.behavior_pairs` already refuses an interval below two clusters. The ordinal H1 delta now reports `ci95 = {"low": None, "high": None}` with `ci95_status = "unavailable_fewer_than_two_intent_clusters"` in that case, plus `cluster_count`; with two or more clusters the value is unchanged and tagged `intent_cluster_bootstrap`. The contract matches the existing null-interval convention in `tests/test_confirmatory_report.py`. Test: `test_ordinal_delta_ci_is_unavailable_with_fewer_than_two_intent_clusters`. `eval/analysis_report.py` is not part of the confirmatory-freeze hash list (`tests/test_confirmatory_freeze.py` passes). Verified: `pytest tests/test_analysis_gates.py tests/test_paired_stats.py tests/test_confirmatory_freeze.py tests/test_literature_matrix_integrity.py` (41 passed; run with the sibling `agent-reliability-protocol` on `PYTHONPATH`).

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (12 days); the readiness gate remains `no_go`. Submitting on exploratory evidence versus the section 13 alternatives is a decision for the author and advisor (decision 12).

## 2026-12-28 entry: requirement alignment before code generation, and application-level generation benchmarks (two preprints)

Search and reading date: 2026-12-28. Two standard web searches (omission/missing-requirement detection in LLM code generation; requirements smells and acceptance-criteria generation) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2604.21505, 2608.21298, 2611.32374, 2606.25550, 2602.08887, 2611.07772, 2508.20744, 2507.20439, 2505.13360, 2605.06445, 2604.24712 and ESEM 2026.82 are already in this matrix and were not re-scored. Only the abstract pages of the two scored sources were read; methods, benchmark names, sample sizes and limitations sections were not inspected. Drive: "Proposta de Mestrado" (last modified 2026-10-28) was read; the connector offers no in-place content edit, so no Drive artifact was changed.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Li et al., [*Bridging the Gap between User Intent and LLM: A Requirement Alignment Approach for Code Generation*](https://arxiv.org/abs/2604.16198) (REA-Coder), arXiv preprint v1, 17 April 2026; no venue listed, not peer-reviewed | Can code generation improve if the model first finds requirement content it misaligns with, rewrites the requirement, generates, and verifies code against the aligned requirement, looping until correct? Five benchmarks, four LLMs (not named on the abstract page) | Reported: outperforms advanced baselines; average gains 7.93%, 30.25%, 26.75%, 8.59%, 8.64% across the five datasets. Limits (inferred): abstract only; aligned-requirement rewriting is itself a requirement-phrasing intervention, and the checking oracle's independence from the rewriter is not visible | Thesis: adjacent context. Rewriting the requirement before generation is a phrasing effect of the kind the B (paraphrase) control isolates; it does not address omitted conditions the model cannot detect. Experiment: none now; if a requirement-rewriting arm is ever considered it must be a separate, labeled condition, not part of B0/B3. Product: a possible mitigation after diagnosis, not evidence for diagnosis. No change to H1/H2 | 4/10: unreviewed preprint, abstract-only read, benchmarks undisclosed on the page, relevant as context |
| Pan et al., [*Toward Functional and Non-Functional Evaluation of Application-Level Code Generation*](https://arxiv.org/abs/2602.03462) (RAL-Bench), arXiv preprint v2, 3 February 2026 (rev. 30 March 2026); no venue listed, not peer-reviewed | Do snippet-level benchmarks transfer to runnable multi-file application generation? Concise requirement derived from a reference project; black-box system tests kept only if they pass on the reference; 16 LLMs, zero-shot, greedy decoding | Reported: no model exceeds a 45% functional score; non-functional quality (five ISO/IEC 25010-inspired dimensions) also weak. Limits (inferred): task count and source projects not on the page; single zero-shot greedy setting; requirement derived from the reference project, so spec-completeness is not varied | Thesis: supports the premise that application-level oracles are harder than function-level ones; the test-filter rule "keep only oracles that pass on the reference" parallels the thesis's oracle-qualification control. Experiment: no change; confirms qualification of oracles against a reference (A) before use. Product: none. No change to H1/H2 | 5/10: unreviewed preprint, abstract-only read, clear oracle-qualification idea, 16-model scope, but sizes undisclosed |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision. No source on omission detection along a natural-language-requirement generation trajectory (T1-T3) was found.

**Offline action (code and tests, not a literature claim).** The 2026-12-27 fix made `eval.analysis_report` report an unavailable interval below two intent clusters, but two sibling callers of `clustered_bootstrap_ci` still published a zero-width "interval" for a single cluster. `eval.context_interaction.analyze_context_interaction` now reports `interaction_ci95 = {"low": None, "high": None}` with `interaction_ci95_status = "unavailable_fewer_than_two_clusters"` (otherwise `"cluster_bootstrap"`), and `eval.prepilot._analysis` does the same for `E1_ci95` with `E1_ci95_status`. Two new tests in `tests/test_context_interaction.py` cover the single-cluster and two-cluster cases. The prepilot guard is defensive (the pre-pilot gate already requires at least twelve intents) and has no dedicated test because `_analysis` needs full provenance fixtures. The change affects diagnostic output only, not confirmatory estimands.

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (11 days); the readiness gate remains `no_go`. Submitting on exploratory evidence versus the section 13 alternatives is a decision for the author and advisor.

## 2026-12-29 entry: process-oriented explainability for agentic entropy (one position preprint)

Search and reading date: 2026-12-29. Two standard web searches (requirements smells and acceptance-criteria
generation; requirement loss, constraint drift and provenance in coding agents) and the arXiv HTML rendering of
2604.16323v2 through a summarising fetch tool (abstract, framework description, example; the paper has no data
section). Deduplicated by arXiv ID: 2611.32374, 2608.21298, 2508.20744, 2611.07772, 2602.08887, 2607.01980,
2606.25550, 2603.00822, 2603.03456, 2603.17104 and 2605.06445 are already in this matrix and were not re-scored.
arXiv 2612.31933 was seen only as a search-listing title whose ID and "submitted 19 Dec 2026" date could not be
confirmed; it is unread and unscored. No source isolating smelly input requirements as the cause of weaker
generated acceptance criteria was found.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Casserini, Facchini and Ferrario, [*Beyond the 'Diff': Addressing Agentic Entropy in Agentic Software Development*](https://arxiv.org/abs/2604.16323), arXiv preprint v2, April 2026; no peer-reviewed venue listed | Can a "process-oriented explainability" framework expose drift between what coding agents do and the intended architecture? Conceptual proposal: a machine-readable conformity structure, reasoning monitoring (tool calls, plans, observations) and a causal reasoning graph, with a hypothetical caching-layer example. No dataset, user study or experiment | No measured result; claims are conceptual. The cognitive-debt index is not operationalised, and the proposed deviation detector depends on the agent's stated intent, which may not reflect what it did (inference, not stated by the authors). | **Thesis:** none; context only, as a motivation-level statement that diff review misses process-level drift, and it must not support a claim that T1-T3 provenance detects condition loss. **Experiment:** none; the architectural-rule "conformity structure" resembles constraint-level tracking by `constraint_id`, but nothing here was tested. **Product:** supports the ICP/differentiation note that a trace graph alone is not an explanation of requirement-condition loss; its "Standardized Agentic Traces" future work overlaps with OpenTelemetry GenAI conventions already tracked. **Action:** none beyond this record. | 3/10: unreviewed position paper with no data or evaluation; useful as framing and vocabulary only. |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision.

**Offline action (code and tests, not a literature claim).** `eval.confirmatory_report.clustered_pr_auc_delta`, the
H2 B3-minus-baseline effect helper used by `eval.h2_detection` and `eval.temporal_comparison_report`, still coerced
`draws` with `max(1, int(draws))`, so `draws=0`, `True`, `2.5` or `"10"` silently produced a one-draw (or truncated)
bootstrap. It now validates `draws` with the same positive-integer guard as `protocol.paired_stats` and raises
`ValueError("draws must be a positive integer ...")`. `tests/test_confirmatory_report.py` gains one test over six bad
values. No provider calls; no change to defaults (2000 draws) or to any estimand.

## 2026-12-30 entry: engineering-constraint following and inference-time process reward models (two preprints)

Search and reading date: 2026-12-30. Two standard web searches (requirements smells and acceptance-criteria generation; requirement forgetting, constraint violation and early detection in coding agents) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2606.07889, 2604.11641, 2610.36584, 2501.04810 and 2612.12229 are already in this matrix and were not re-scored; 2602.13611 was seen only as a search-listing title and is unread and unscored. Only the abstract pages of the two scored sources were read; full methods and limitations sections were not inspected.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Zhu et al., [*ANCHOR: Assessing Naturalistic Constraint Hierarchies and Ordering in Repository-Grounded Agentic Coding*](https://arxiv.org/abs/2610.16859), arXiv preprint v3, 17 Nov 2026; no peer-reviewed venue listed | Does a functionally correct patch still violate developer constraints (scope, workflow order, validation, tool use, reporting)? 358 tasks, 10 categories / 78 leaf types, 19 agent configurations; atomic constraints combined into AND/THEN/PRIORITY relations; diff and trajectory scored by rule-based and LLM judges | Reported: best system 70.1% atomic and 63.7% relation compliance; 19.0% of tasks pass every item; 50-instance engineer audit rated constraints 94-96% feasible/consistent/realistic; adding constraints moved completion by about +0.7 points. Limits: small audit, partly LLM-judged, not peer-reviewed | Thesis: context only; constraints here are imposed on the agent, not conditions present in a requirement, so it does not test requirement-smell effects. Experiment: supports scoring per atomic constraint plus ordering relations, which is compatible with per-constraint_id metrics; no change made. Product: shows demand for constraint-level compliance reports. Action: none beyond registering | 5/10: detailed benchmark with an audit, but preprint, LLM judges, adjacent construct |
| Gandhi et al., [*When Agents go Astray: Course-Correcting SWE Agents with PRMs*](https://arxiv.org/abs/2509.02360) (SWE-PRM), arXiv preprint v2, 21 Oct 2025; no peer-reviewed venue listed | Can an inference-time process reward model detect and correct trajectory-level inefficiencies (looping, redundant exploration, failure to stop) during execution? SWE-bench Verified; taxonomy-guided versus unguided versus action-prescriptive feedback | Reported: resolution 40.0% to 50.6% with closed-source PRMs; taxonomy-guided feedback best; cost figure has no stated unit. Limits: one benchmark, no variance reported on the abstract page | Thesis: none; it targets inefficiency, not requirement-condition loss. Product: precedent for in-run intervention, which stays outside the confirmatory claim. Action: none | 4/10: preprint, abstract only, adjacent problem |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision. No source on omission detection along a T1-T3 trajectory was found.

**Offline action (code and tests, not a literature claim).** `eval.confirmatory_report.shuffled_negative_control` returned only `pr_auc`, which is 0.0 by convention when there are no positives and is otherwise only meaningful against prevalence (a label-independent ranking has expected PR-AUC near prevalence). It now also reports `positives`, `prevalence` and `pr_auc_defined`. One new test in `tests/test_h2_robustness.py`. The candidate-freeze hash for `eval/confirmatory_report.py` in `docs/thesis/confirmatory-freeze.json` was refreshed. No provider calls; no estimand or default changed. Verification: 297 passed, 2 skipped on the freeze/H2/confirmatory/readiness/prepilot subset (after installing the sibling ARP clone; the 33 collection errors seen without it were a missing `agent_reliability_protocol` module).

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (9 days); the readiness gate remains `no_go`. Drive: the "Proposta de Mestrado" document was last modified 2026-10-28 and is not editable through this connector (canEdit false); no Drive edit was proposed today.

## 2026-12-31 entry: repository-evidence specification refinement and spec recovery from agent sessions (two preprints)

Search and reading date: 2026-12-31. Two standard web searches (requirements ambiguity and generated acceptance criteria or tests; omitted-requirement detection and early warning in coding-agent trajectories) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2607.10277, 2610.35333, 2607.09510, 2607.06184, 2610.37434, 2606.16988, 2609.10416, 2606.07889, 2604.11641 and 2508.06888 are already in this matrix and were not re-scored. No source isolating smelly input requirements as the cause of weaker generated acceptance criteria, and none detecting omission along a T1-T3 trajectory, was found.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Fahim et al., [*Bug Report Specification Refinement with Trajectory Guidance for Automated Program Repair*](https://arxiv.org/abs/2607.07882) (TrajSpec), arXiv preprint v1, 8 Jul 2026 (cs.SE); no peer-reviewed venue listed | Does refining an under-specified bug report with repository evidence improve repair? A trajectory-collection agent runs on the pre-fix repository; evidence is organised in three levels, a refined report is drafted and reviewed against the repository. All 300 SWE-Bench Lite instances (Mini-SWE-Agent V2) and a stratified 100-instance sample (Agentless, AutoCodeRover) | Reported Pass@1 gains, e.g. 41.00 to 59.67% (GPT-5-mini) and 41.00 to 71.00% (Agentless, 100 instances); removing the repository review or the hierarchical evidence drops GPT-5-mini to about 48%. Single benchmark, SWE-Bench Lite contamination risk not addressed on the abstract page, no limitations section read, only the abstract was read. | **Thesis:** adjacent. It supports the premise that a weaker specification degrades downstream agent output, but the manipulation is "refine the report", not a controlled clean/defective pair with labelled smell families, so it does not support H1. **Experiment:** reinforces keeping the clean-versus-defective pair as the only H1 manipulation; no change. **Product:** a refine-then-verify-against-evidence step is a possible remediation stage after diagnosis; context only. | 4/10: preprint from an established SE group with ablations, but abstract-only reading, one benchmark and an outcome (Pass@1) unrelated to requirement-condition loss. |
| Paltenghi and Chandra, [*AfterVibe: What Remains When the Conversation Ends*](https://arxiv.org/abs/2607.09900), arXiv preprint v1, 10 Jul 2026 (cs.SE); no peer-reviewed venue listed | Can a natural-language spec be recovered from a vibe-coding session so that a blind agent regenerates equivalent code? 72 real-world sessions from one company; LLM spec extraction, blind regeneration, multi-tier grading, iterative refinement | Reported mean regeneration score 5.06/6.0, rising to 5.74 with refinement; recovered specs reported to outperform existing human-authored descriptions. One company's internal sessions; grading pipeline described only at a high level; LLM-graded equivalence; abstract only. | **Thesis:** adjacent; it shows intent can be lost between conversation and artifact and partly recovered, but measures regeneration equivalence, not loss of a testable condition, and does not support H2. **Experiment:** a blind regeneration-from-spec check is a candidate construct-validity probe for the label plane (does the criterion set still pin the original constraint?); not adopted, needs a human decision. **Product:** context for spec-as-primary-artifact review. | 3/10: preprint, abstract only, proprietary data, LLM-based grading and a different construct. |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision. Both sources are context, not claims; the only candidate (blind regeneration probe for labels) is recorded for the author and not implemented.

**Offline action (docs and test, not a literature claim).** `protocol.paired_stats.clustered_bootstrap_ci` returns `(0.0, 0.0)` for no clusters and a zero-width interval for a single cluster; all in-repo callers (`eval.analysis_report`, `eval.prepilot`, `eval.context_interaction`, `label_plane.behavior_pairs`, `summarize_binary_pairs`) already guard with a two-cluster check and report an `unavailable_*` status. The docstring now states that contract and `tests/test_paired_stats_finite_inputs.py` pins the single-cluster degenerate interval so the guard cannot be dropped silently. No behaviour change, no provider calls.

**Human decision still open (timeline).** The ISSTA 2027 mandatory abstract is due 8 January 2027 (8 days); the readiness gate remains `no_go`. Drive: "Proposta de Mestrado" last modified 2026-10-28, not editable through this connector (canEdit false); no Drive edit proposed today.

## 2027-01-01 entry: reference-aligned trajectory diagnosis of post-localisation failures (one preprint)

Search and reading date: 2027-01-01. Two standard web searches (omitted conditions and generated acceptance criteria; early detection of requirement violation in coding-agent trajectories) and one arXiv abstract-page fetch. Deduplicated by arXiv ID: 2608.01000, 2611.20195, 2604.21505, 2602.17037, 2505.13360, 2507.20439 and 2607.09510 are already in this matrix and were not re-scored. Only the abstract page of the scored source was read; the full method and limitations sections were not inspected. No source detecting omission along a T1-T3 trajectory was found.

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Kim et al., [*Coherence Collapse: Diagnosing Why Code Agents Fail After Reaching the Right Code*](https://arxiv.org/abs/2603.24631) (TrajEval), arXiv preprint v2, 26 May 2026 (cs.SE); no peer-reviewed venue listed | Where do failing code-agent trajectories go wrong? Training-free decomposition into search/read/edit stages aligned to the reference patch, plus a reference-free consensus variant; 16,758 trajectories, three agent architectures, seven models, SWE-bench Verified and PolyBench Verified | Reported: 60-69% of failures on SWE-Agent/OpenHands edit the correct functions yet yield wrong patches; "coherence collapse" (reaching correct code, then overwriting it) is the largest theme in that residual; an edit-commit checkpoint recovered 5/5 cases where the gold patch appeared mid-trajectory; the reference-free variant gave +3.0 pp Pass@1 on GPT-5 at p=0.08 (directional). Limits: alignment needs a reference patch; checkpoint result rests on 5 cases; no limitations section; abstract only | **Thesis:** adjacent. It shows that failure can be invisible to localisation-style process signals and that final-artifact loss can follow an earlier correct state, but it is not about requirement conditions and does not support H2. **Experiment:** motivates recording intermediate-artifact snapshots (T3) so that a condition present mid-run and absent at T4 can be distinguished from a condition never realised; nothing adopted. Its reference-aligned features are outcome-derived and must stay out of B0/B3. **Product:** context for edit-commit checkpoints as a remediation stage. **Action:** none beyond registering | 4/10: large trajectory sample and multiple architectures, but preprint, abstract only, SWE-bench contamination and a different construct |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision.

**Offline action (code and tests, not a literature claim).** `protocol.power.estimate_sign_flip_power` (the H1 power simulation) accepted `simulations=True`, `2.5` or `"10"`, a non-integer `n_clusters`, `monte_carlo_draws=0`, and `standardized_effect=nan` or `inf`, producing silently degenerate power estimates. It now requires positive integers for `n_clusters`, `simulations` and `monte_carlo_draws`, and a finite non-negative numeric effect and numeric `alpha`; defaults and estimands are unchanged. `tests/test_power_analysis.py` gains one test over ten bad values. The candidate freeze manifest hash for `protocol/power.py` was regenerated (`make freeze-candidate`; candidate status only). No provider calls.

**Human decision still open (timeline, urgent).** The ISSTA 2027 mandatory abstract is due Fri 8 January 2027 (7 days); the full paper is due 11 January. The readiness gate remains `no_go` (no frozen corpus, labels, second provider or blinded reviews), so no confirmatory H1/H2 result can exist by then. Decision 12 in `docs/preregistration/2026-11-07-pending-human-decisions.md` (advisor + Dante) must be made before the abstract deadline. Drive: "Proposta de Mestrado" last modified 2026-10-28, not editable through this connector (canEdit false).

## 2027-01-02 entry: denial-aware causal provenance (one preprint, context only)

Search and reading date: 2027-01-02. Two standard web searches (acceptance-criteria omission downstream; provenance tracing for constraint loss in agent traces) and two arXiv abstract-page fetches. Deduplicated by arXiv ID: 2606.04990, 2607.01236 and 2608.01000 are already in this matrix and were not re-scored. Only the abstract page of the scored source was read; method details and limitations sections were not inspected. No source detecting requirement or constraint loss along a T1-T3 trajectory was found (consistent with prior entries).

| Source / status | Question, sample and method | Findings / limitations | Thesis, experiment, product and action | Credibility |
| --- | --- | --- | --- | ---: |
| Chinaei, [*Causality Laundering: Denial-Feedback Leakage in Tool-Calling LLM Agents*](https://arxiv.org/abs/2604.04035), arXiv preprint v1, 5 April 2026 (single author; no peer-reviewed venue listed) | Can a denied tool action still leak information through later benign calls? Agentic Reference Monitor over a provenance graph with field-level provenance, integrity lattice and counterfactual edges from denied actions; three attack scenarios | Reported: the monitor blocks the three scenarios that flat provenance misses, with sub-millisecond overhead. Limitations: three controlled scenarios, security rather than requirement-loss setting, no dataset described, abstract only read | Thesis: context only; it shows flat provenance can miss influence of non-executed events, an analogy for conditions dropped without any trace event, not evidence for H1/H2. Experiment: no change. Product: note that a monitoring product should record denied/omitted steps as events. Action: none beyond this record | 4 |

Decision impact: none on H1/H2, B0/B3, estimands or frozen material. No source contradicts a current decision.

**Offline action (code and tests, not a literature claim).** `protocol.irr.cohens_kappa` crashed with `TypeError` on mixed-type category labels (e.g. `1` and `"a"`) because categories were sorted directly; it now sorts by `repr` (order does not affect the result). Docstrings for `percent_agreement` and `cohens_kappa` now state that empty input returns 0.0 and that a single shared category returns 1.0 although kappa is undefined, so callers must require two observed categories before making reliability claims. `tests/test_irr.py` gains two tests pinning these conventions. Krippendorff alpha (the primary IRR path) is unchanged.

**Human decision still open (timeline, urgent).** The ISSTA 2027 mandatory abstract is due Fri 8 January 2027 (6 days); the readiness gate remains `no_go`. Decision 12 in `docs/preregistration/2026-11-07-pending-human-decisions.md` must be made before the abstract deadline. Drive: "Proposta de Mestrado" last modified 2026-10-28, canEdit false through this connector; no Drive edit proposed.
