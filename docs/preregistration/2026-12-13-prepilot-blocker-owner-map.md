# Pre-pilot readiness blocker owner map (2026-12-13)

Status: non-confirmatory working document. It lists, verbatim, every blocker that
`make prepilot-readiness` reports for `data/prepilot/launch-plan.candidate.json` and names who must act.
**Nothing here clears a blocker, adopts a design, or authorizes provider spend.** The readiness decision is
`no_go` with 23 blockers; all of them need a human act (people, credentials, approval or a frozen
artifact). `tests/test_prepilot_blocker_owner_map.py` fails if the gate adds, renames or removes a blocker without
this file being updated, so the map cannot silently drift.

| Blocker (verbatim) | Owner | Concrete next action | Note |
| --- | --- | --- | --- |
| `provider configuration 1 has not passed qualification` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider configuration 1 lacks a qualification report` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider configuration 1 lacks a verified pre-final boundary` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider configuration 1 lacks a configuration hash` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider/model configurations must be distinct` | Dante | Choose two different provider/model pairs. | None. |
| `provider configuration 2 has not passed qualification` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider configuration 2 lacks a qualification report` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider configuration 2 lacks a verified pre-final boundary` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `provider configuration 2 lacks a configuration hash` | Dante (accounts, credentials, budget authority) | Run qualification for two distinct runtime-native provider/model configurations; record the report, verified pre-final boundary and sha256 configuration hash in the launch plan. | Provider spend needs explicit authorization; none is implied by this map. |
| `annotation rubric is not frozen` | Dante + advisor | Freeze the rubric (hash) before any packet is built. | Methodological decision. |
| `at least two trained annotators are required` | Dante + advisor | Name and train at least two annotators distinct from the author. | People, not code. |
| `duplicate subset is not selected outcome-blind` | Dante | Select the duplicate subset outcome-blind with a recorded seed before any signal is read. | Can be prepared offline once the corpus is frozen. |
| `annotation blinding has not been verified` | Dante | Run the blinding audit on the built packets. | Requires built packets. |
| `adjudication owner is missing` | Dante + advisor | Name a separate adjudicator. | People. |
| `provider budget and contingency must be estimated and approved` | Dante | Estimate and approve provider cost plus contingency (see eval.prepilot_envelope). | Approval is a human act. |
| `annotation effort has not been estimated` | Dante | Estimate hours per annotator with eval.prepilot_envelope. | Offline calculation possible. |
| `go/no-go gate is not approved: advisor_authorized_pre_pilot` | Dante + advisor | Approve each named gate only after its evidence exists. | Approving without evidence would void the gate. |
| `go/no-go gate is not approved: corpus_gate` | Dante + advisor | Approve each named gate only after its evidence exists. | Approving without evidence would void the gate. |
| `go/no-go gate is not approved: provider_gate` | Dante + advisor | Approve each named gate only after its evidence exists. | Approving without evidence would void the gate. |
| `go/no-go gate is not approved: annotation_gate` | Dante + advisor | Approve each named gate only after its evidence exists. | Approving without evidence would void the gate. |
| `go/no-go gate is not approved: leakage_gate` | Dante + advisor | Approve each named gate only after its evidence exists. | Approving without evidence would void the gate. |
| `go/no-go gate is not approved: budget_gate` | Dante | Estimate and approve provider cost plus contingency (see eval.prepilot_envelope). | Approval is a human act. |
| `go/no-go gate is not approved: reproducibility_gate` | Dante + advisor | Approve each named gate only after its evidence exists. | Approving without evidence would void the gate. |
