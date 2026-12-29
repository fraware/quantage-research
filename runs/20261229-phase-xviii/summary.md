# Phase XVIII · Recovery before external qualification

The [development investigator](../../core/README.md) recovered the known H05 preparation failure and generated the controlled-Z repair for every tested size. It also exposed a decision problem with a strict advantage for adaptive measurement. This cycle does not demonstrate a new autonomous discovery. The externally held evaluation remains blocked.

## Development evidence

The [protocol](protocol.md) and exact input digests were registered in 08deb4d37dd7f623babbb483fb3f232496655f4e. Base 360edb30f8662d2322902c65afd959de619885e0. All cases were previously seen. The 25 G, 17 H, 11 I and 6 J files use archived identifiers. The analyzer sees source plus neutral diagnostic metadata only. Selection of tests and repair classes was informed by prior findings. No candidate software was executed. Reproduction commands, environment and limitations are in the [guide](../../core/README.md).

| File outcome | Count | Interpretation |
|---|---:|---|
| Contradiction | 1 | H05, product premeasurement state |
| Conditional conflict | 4 | G27, G29, H06 and I02 |
| Ambiguous | 1 | H16, unrestricted reconstruction from Z counts |
| Compatible | 8 | G04, I04, I05, I10, I13, J02, J03, J07 |
| Abstained | 45 | Includes truncated H04 and domain-sensitive G07 |

The XVII adapter abstained on all 59. The new report categories differ. Fourteen files received scoped results, not fourteen verified defects. No complete implementation was certified. Sensitivity, precision, repair success on fresh cases and human utility remain unknown. [Per-file evidence](records.jsonl) retains all 55 extracted measured paths, including correlated size probes on nine files. [Summary](../../core/qualify.json) lists outcomes. Conditional and ambiguous results are not unconditional defect claims.

H05 has a probability-one product event, plus on site zero in X and all remaining sites zero in Z. The [generated edit](H05.patch) changes one repeated gate, yielding positive GHZ at widths two through eight and probability 1/4 on that event. This recovers a known post-review repair. All tested bindings, measurement maps and unaffected recovered paths are checked. The word law changes, the degree intended by the author is uncertain and no downstream timing or hardware result is established. The prior [fanout recurrence](../../formal/Fanout.lean) addresses arbitrary widths under its gate semantics.

H06 returns 0.625 on a three-site plus product for a stated threshold of 0.5. G27 returns relative frequencies with squared norm 1/2 for balanced counts under the ket interpretation. G29's four local selectors all yield purity and fidelity 1/2 under the traced receiver. I02 yields four copies for three requested in a repetition subroutine. Whether this alters an observed quantity depends on the preparation. I10's intermediate ket agrees after the first gate, despite fidelity 1/4 at the final stage. J02, J03 and the supported portion of J07 preserve ideal action and odd copy counts. Local folding, hardware effects and metadata remain outside the check.

## Post-review research findings

1. [Adaptive discrimination](../../core/ADAPTIVE.md). For four ideal hypotheses motivated by H05 and per-site X/Z measurements, the optimal base-two error exponents are 1 for adaptive and 2/3 for fixed settings at every width ≥3. The four-shot errors are 63/1024 versus 27/256. Direct state enumeration, a separate integer recurrence and a compiler-backed Lean calculation check the finite result. The [all-horizon proof](../../core/ALL_HORIZONS.md) establishes exact optimal causal error 2^(−h) − 4^(−h)/4 under the uniform prior by induction with 56 integer certificates. A separate linear program recovers rational certificates checked exactly. The optimal fixed design uses floor(2h/3) all-X settings and the remaining shots in XZZ, with a tie at h = 3. Exact enumeration covers 12,870 schedule multisets through eight shots. The general proofs are outside Lean. The four-state comparison was added after the initial protocol and is exploratory.
2. [Full histogram](../../core/HISTOGRAM.md). Lean checks constructive feasibility, endpoints, sharpness and the singleton criterion on integer capacities. Independent enumeration covers 47,650 compatible targets and 20,415 explicit two-site matrices. Physical reduction and real-valued capacities remain mathematical arguments. Observed histograms need uncertainty sets.
3. [Calibration](../../core/CALIBRATION.md). Under the stated stress assumptions, planning totals are 57,869 shots for cyclic and 168,939 for reflection routing. Their equal nonvacuum allocation controls cost 122,134 and 919,481 respectively. Fixed routing abstains. Fresh measurements must pass the gate. There is no matched device evidence.
4. [Cost replay](../../core/cost.json). For profiles (1,1),(5,1),(7,3), weights (1,1/2,−1/2) exactly cancel both affine terms. The original weights do not. This permits retrospective reweighting if individual observations exist. Under independent binary observations with the Phase XVII synthetic means and shots proportional to absolute coefficient, uniform linear extrapolation minimizes RMSE among six alternatives at 18,480 shots for all four strengths. At 1,848,000 shots it wins at the two lower levels. Seven profiles win narrowly at the two higher levels. Layer exposure and optimizer costs differ. These were analytically evaluated model comparisons, not measured shot campaigns.

## Verification and release

Run the [workflow](../../.github/workflows/phase11.yml) for deterministic replays, the Qiskit reconstruction of extracted gates and Lean checks. No random seed is needed. CI artifacts include environment versions. Independent arithmetic and native reconstruction do not establish correctness of arbitrary source extraction. The external pilot remains at 0/24. No external messages, hardware jobs or spending. Do not consume the external cohort until the decision categories, qualification references and custodian have been agreed. C23 remains reserved.
