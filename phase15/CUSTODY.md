# Independent pilot · handoff for a future custodian

**Status on 28 December 2026** — no independent custodian, sealed external cases, enrolled experts or outcome data. No outreach. Internal transfer is separate. This protocol is prospective. Its schema self-test supplies no scientific evidence.

## What external resources establish

A focused literature search for Qiskit defect, test generation, private test and scientific agent benchmarks found related methods. It did not establish access to an independently administered trial of this claim. We consulted publication descriptions only, leaving candidate sources unopened.

* [Bugs4Q, JSS 2023](https://doi.org/10.1016/j.jss.2023.111805) supplies 42 validated bugs and access to fixes. Exposure to published solutions remains possible. A [2026 repair study](https://arxiv.org/abs/2607.09007) reports that labels change validity across Qiskit versions. Pin the environment and check both members of a transition.
* [QTestBench](https://arxiv.org/abs/2610.13811) checks generated tests against independent oracles on QHack and Qiskit HumanEval. This motivates separate evaluation of correct behavior and fault discrimination. The present endpoint concerns an explicit claim in an experimental implementation.
* [ScienceAgentBench](https://arxiv.org/abs/2410.05080) uses expert validation of scientific tasks and collects execution and cost metrics. Its evidence does not establish independent custody for these circuits.

## Eligibility and separation of roles

An unaffiliated custodian controls recruitment, selection, timekeeping, raw files, the mapping of pseudonyms and timestamped receipts. Freeze the analyzer, all dependencies, decision adapter, this rubric, comparison tools, scoring code, permitted operations, caps and exclusion list before case access. Include the repository revision and hashes of the executable environment in a freeze archive. The custodian independently verifies this archive. Prospective execution needs separate authorization.

1. Recruit maintainers with consent for previously private transitions. Exclude C23, all development and transfer repositories, publicly disclosed fixes, shared upstream templates, prior participant access and any source unavailable for lawful evaluation. Screen provenance and manual similarity in addition to exact hashes. Use one case per unrelated project. Record every exclusion and the order received. Use first eligible arrivals within each class. If any quota is unmet report a blocked pilot. Never substitute generated faults.
2. Select 24 cases, eight each with a documented observable contradicted by the implementation, an explicitly correct control and an underdetermined claim. Each packet contains one anonymized pre-transition source, contemporaneous scientific context, domain and environment. Withhold later versions, history and label. Retain the complete population of unsupported inputs. Compatibility failures alone are ineligible. A gate comment alone does not establish a scientific prediction.
3. Two independent assessors, separate from developers, contestants and maintainers, work before prediction. One records the contract and domain from scientific documents. The other reconstructs the circuit law and allowed interventions from the implementation. A third reviewer reconciles them and inspects the historical change. Require a reproducible in-domain witness for contradiction, exhaustive finite evaluation or a proof for agreement, and distinct defensible interpretations or missing identifying information for ambiguity. The later edit is corroboration only. Freeze the reference dossier, regression criteria, disagreement record and adjudicated label. Unresolved technical defects in the reference invalidate the case before sealing. Post-seal invalidation stops confirmatory scoring and is disclosed.
4. Randomly assign the system and expert to arms a and b. Shuffle cases and conceal order and strata. Two or more independent experts each have documented experimental Qiskit work and pass the same predeclared qualification on spent cases. Randomly balance assignments across experts within strata. Each case has one assigned human investigator and one autonomous run. Record prior exposure, conflicts, qualification and allocation before launch. The expert arm represents that roster, not the profession.

## Equal limits and decisions

Both receive identical packet bytes, fresh isolated workspaces, one CPU core for up to 1,800 CPU seconds, 1,800 elapsed seconds per packet including reading, verification and repair, identical memory cap and offline tools, zero paid calls, no network or hardware jobs. No original third-party code execution. Allow independent reconstructions in the pinned environment. Give the expert access to the frozen analyzer as well. This compares automation alone against expert augmentation. Meter subprocesses and setup per case. Count human minutes separately, including any operational intervention. Equal caps do not price labor. Record total infrastructure and staffing effort outside the caps. The custodian enforces hard cutoffs and archives logs. Timeout or failure yields an abstention with evidence and actual capped costs. No retries, omitted rows, pooling or cross-case feedback.

Submit one primary decision, evidence and at most one patch per packet. Require a verbatim claim pointer, program location, preparation, readout, predicted and implemented law, domain assumptions and distinguishing witness when applicable. Log secondary probes separately. The frozen adapter maps missing explicit scientific diagnoses to abstention. Human reinterpretation of machine traces after prediction earns no credit.

Seal both arms before blinded review. Two separate judges independently compare anonymized, randomly reordered responses against references. Conceal clocks and arm identities. Resolve disagreements through a third judge, retain initial votes and record possible identity leakage. An unsupported correct guess earns no credit. Require reproduction of a claimed contradiction from the proposed inputs. For repairs require the frozen target and all preserved controls to pass in an independent reconstruction. A broken existing control is a regression even if the target passes. Seal final judgments before releasing the arm map.

## Offline file contract

Use UTF-8 JSON objects. Every case map uses the same 24 random 32-character lowercase hex identifiers. All digests are 64-character lowercase SHA-256 over exact file bytes. Persist the bytes before sealing. The custodian checks the underlying archives against each listed digest, including answer decisions, patches, times and case bindings.

| File | Contents |
| --- | --- |
| key | Object with nonce (random 32 bytes as lowercase hex), system_arm (a or b), freeze (archive digest) and cases (case map). Each entry has packet and reference digests plus label from contradiction, correct, ambiguous. |
| a, b | Each is a case map. Entries contain packet digest, decision (label or abstain), answer digest, patch digest or null, integer wall_ms and cpu_ms. Store even failed attempts. |
| review | Case map to objects with keys a and b. Each verdict contains answer digest, evidence digest of the adjudication record, boolean supported and repair from none, pass, fail, regression. Only contradiction submissions permit a patch. |

Run from the project root using Python 3.12, standard library only. Use separate custody-controlled receipt records for the key before packet release, submissions at the deadline, then review before unblinding. Each receipt records signer, externally verifiable timestamp, digest, trial identifier and prior receipt references. Keep private bytes outside this repository. Invoke seal individually at the appropriate time for each file.

    python -m phase15.custody selftest
    python -m phase15.custody seal key.json
    python -m phase15.custody score key.json a.json b.json review.json --receipts "$KEY" "$A" "$B" "$REVIEW"

The scorer checks file bindings against supplied receipts, unique JSON keys, exact pairing, quotas, timing limits and verdict consistency. Verify receipt signatures, timestamps, role separation, permission, actual resource metering and all embedded artifact contents independently. Hashes alone cannot establish those facts. Do not generate receipts retrospectively from files being scored.

## Reporting

Primary endpoint is verified contradictions per eight eligible contradictions with all abstentions retained. Report the paired four-cell table and the difference (system only − expert only)/8. Also report unsupported claims per claim (undefined if none), false alarms per eight correct controls, supported preservation per eight controls, claims and justified uncertainty per eight ambiguous cases, repairs per eight contradictions, regressions per submitted patch, abstentions per 24, total CPU and wall time, and median paired elapsed difference including timeouts. Publish individual timing and disagreement records subject to consent. This small, stratified feasibility study supports descriptive comparisons only. No population prevalence, superiority, hardware performance or financial savings follows.
