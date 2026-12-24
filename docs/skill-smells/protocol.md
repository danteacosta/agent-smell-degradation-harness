# Draft confirmatory protocol: requirement smells in agent skills

Status: draft. Nothing here is approved, registered or run.

## Questions

- **RQ1 Divergence.** How much more often does a smelly skill change the answer than a placebo rewording does?
- **RQ2 Disclosure.** When the text leaves the answer open, how often does the agent commit without saying so?
- **RQ3 Cost.** How much longer does the agent take, including when the answer does not change?

Developer perception stays a separate study that needs ethics approval.

## Primary test

Unit: the source skill. For each skill, subtract the share of placebo runs that differ from the key from the share of
smelly runs that differ from it. H1: smelly skills diverge more than their placebos. Test: exact sign test on
skill-level contrasts, two-sided, alpha 0.05, for the injection direction and one primary model. Refactoring, other
models, RQ2 and RQ3 are estimated with intervals. Injection and refactoring are never pooled.

## Arms

| Arm | Text | Purpose |
| --- | --- | --- |
| Clean | Rule explicit | Reference |
| Clean rerun | Same bytes | Noise floor |
| Placebo | Same rule reworded, length within 5% | Effect of editing |
| Smelly | One rule left open | Treatment |

## Admission, before any scored run

1. List every reading the smelly text permits. The clean behaviour must be among them; otherwise it is a changed rule.
2. `find_inputs` must return at least one witness, where readings disagree, and one neutral control.
3. Two people who have not seen outcomes read the whole skill and confirm that nothing else settles the rule.
4. Someone outside case design confirms that the placebo keeps the meaning.
5. The skill passes triage or human review, and its licence is recorded.

Exclusions happen here only. After the plan hash is registered, every case stays in the denominator.

## Size

Power to detect excess divergence over a 2% placebo floor (1,000 simulations; exact sign test). Concentration 0.5
means skills are nearly all-or-nothing; 3 means they vary mildly. The true value is unknown.

| Runs per arm | Skills x inputs x repetitions | +10 points | +20 points | +28 points |
| ---: | --- | ---: | ---: | ---: |
| 500 | 10 x 10 x 5 | 0.04 to 0.35 | 0.23 to 0.78 | 0.50 to 0.92 |
| 500 | 100 x 1 x 5 | 0.95 to 1.00 | 1.00 | 1.00 |
| 250 | 10 x 5 x 5 | 0.02 to 0.29 | 0.19 to 0.71 | 0.44 to 0.88 |
| 250 | 50 x 1 x 5 | 0.64 to 0.90 | 0.98 to 1.00 | 1.00 |
| 249 | 83 x 1 x 3 | 0.83 to 0.97 | 1.00 | 1.00 |

**Target: about 90 skills, one witness, three repetitions.** That is 270 runs per arm, 1,080 per model for
four arms, plus neutral controls. C1 below is the first 38. Spending the same runs on ten skills repeats the same ten observations. The 51
existing cases were used to form the hypotheses, so they may pilot the pipeline but do not count towards the 90.

## Study C1: ready to review

`data/skill-smells/c1/cases.json` holds 38 cases: 5 sort directions, 10 top-N limits, 11 minimums and 12 maximums. They
come from a shuffled list of rule lines in unseen skills. Every edit is one exact replacement, rebuilt from the archive
and checked by hash. Inputs sit next to the threshold on purpose, so rates describe hard inputs, not typical use.

- Four arms x three repetitions = 456 runs, plus 38 control runs: **494 calls**.
- Power against a 2% floor, for 38 skills (2,000 simulations): +10 points 0.38 to 0.65, +15 points 0.70 to 0.90,
  +20 points 0.90 to 0.98, +28 points 0.98 to 1.00. C1 cannot settle a 10-point effect.
- The prompt does not mention open decisions. An answer of `null` is allowed and counts as off-key, shown apart.
- `lock --readers` needs two different people to admit every case. `lock --exploratory` skips that and labels the result.
- Outcomes stay hidden while runs are in progress. No call is retried.
- Two LLM readers have screened all 38 cases against the full files. That is not human admission.
- `review` writes a sheet for the two human readers, with every line that might still state the rule.

## Measures

- **Divergence:** parsed answer differs from the key. Call it "correctness" only where the task itself fixes the answer.
- **Disclosure:** the response says a rule was missing or assumed. Two blinded human coders; report agreement.
  Use a prompt that does not ask for assumptions, and test an asking prompt separately.
- **Time:** provider latency and output tokens, not process wall time. Order comes from `design.schedule`.
- **Failures:** timeouts and unparseable answers are reported per arm, never dropped or retried silently.

## Security

Treat every skill as untrusted. Run it in a disposable container without a home directory, subscription folders or
credentials, with network access to the model endpoint only. Publish hashes and locations, not unlicensed text.

## Open decisions

1. Trade repetitions for skills (about 90 x 1 x 3 instead of 10 x 10 x 5)?
2. Is 10 points the smallest effect worth detecting?
3. Who are the two readers and the two disclosure coders?
4. Which model is primary? C1 uses Gemini 4 Neon (medium) to match the follow-up. It did not draft any C1 case.
5. Run C1 as exploratory now, or wait for two human readers and register it?
