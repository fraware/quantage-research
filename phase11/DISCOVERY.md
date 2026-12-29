# Scientific reasoning under transfer

## What counts as a discovery

The primary [protocol](../runs/20261225-phase-xi/protocol.md) asks for a demonstrable contradiction of a scientific claim in its documented domain. We kept code as data. Each collection uses different repositories, ordinary publicly searchable source, retained names and a supplied example width. Source acquisition and conditional references were assigned to a separate internal curator, with access to the same project. Predictions precede opening the assessments. There is no external custody, hidden historical correction label, random sample, independent human decision or guarantee against training exposure. The collections do not estimate sensitivity or prevalence. Budgets differ across algorithms.

| Collection | Method freeze | Predictions | Reference | Status |
|---|---|---|---|---|
| B, 12 | c4d95aba | 1636bfb7 | [B assessments](blind.md) | Primary |
| R, 12 | 2f5b3efe | fa40f877 | [R assessments](fresh.md) | Exploratory after B |
| G, 12 | 8f645b4c | 6a891842 | [G assessments](gates.md) | Exploratory after R |

**Primary outcome, zero confirmed autonomous discoveries in twelve cases.** No frozen output on either supplemental collection establishes an erroneous historical scientific result. Scope conditions, abstention and failures are central to interpretation.

## B, what failed

The first analyzer identifies an output in B04, B05, B08 and B09. B04 is a signed parity. B05 is the square-root overlap with the ideal endpoint law, and the sole phase-ambiguity question is unnecessary under its explicit distribution contract. B08 returns endpoint mass on the tested encoding. Two-bit even fraction is identical. The untested fractional parser fallback in B08 is a separate manual concern. The other eight have no output match. No defect verdict was made.

**One of the four identifications is false.** B09 computes intersection mass Σ min(p,q) = 1−TV. The menu accidentally supports squared overlap. For p=(1/2,1/2), q=(3/4,1/4) the true score is 3/4 versus (2+√3)/4. A probe family that omits an alternative statistic can confidently mislabel a function despite matching all its probes.

The original adapter omitted the required target field for Phase X. Its predictions record unsupported for all twelve. The separate replay supplies target=None for every input and recovers output matches on B04 and B12, plus intermediates in B11. Lexical hits occur on 11/12. The adapter failure is preserved in [original predictions](../runs/20261225-phase-xi/predictions.json). Using 16 Python hash seeds disclosed four raw variants of B09 from last-loop variable values and adaptive probe selection. The return-level labels were identical, including the error. Seed 4 reproduces the saved first file byte for byte. It was chosen after observing variation. No findings depend on that seed. No attempt has been made to present the arbitrary intermediate loop variables as stable scientific quantities.

## R, new data after revision

The [revised analyzer](transfer.py) interprets bounded helper calls and uses unequal totals and partially overlapping distributions. It gets eight B cases after refitting. On the new R collection the Phase X baseline gets no return, the first Phase XI analyzer gets four, and the revised method finds seven cases with interpretable returns, one conditional on input units. Eleven contain lexical clues. The following mapping reflects source review of the [predictions](../runs/20261225-phase-xi/fresh_predictions.json).

| Cases | Statistical interpretation | Boundaries |
|---|---|---|
| R02 | Intersection mass for equal totals | For raw counts one common divisor changes the score for unequal totals |
| R04, R10 | Squared overlap | Observed totals local to each argument |
| R06 | Squared overlap and TV | Probability inputs |
| R07 | Overlap coefficient and TV | Positive sample totals |
| R08 | Squared overlap | Probability inputs |
| R12 | Squared overlap helper | Internal normalized inputs. No claim for the normalized benchmark wrapper |
| R01, R03, R05, R09, R11 | No match | Abstentions |

R02 yields an automatic numerical witness. Histograms with totals 64 and 128, proportions (1/2,1/2) and (3/4,1/4), return 1 instead of the normalized 3/4. The actual calls each request 1024 shots. If complete, they meet the equal-total precondition. Treat the finding as a precondition. An appropriate helper repair divides by each positive total separately and preserves equal-total results. The separate, consequential preparation problem and independent Aer reproduction are in [CIRCUITS.md](CIRCUITS.md). They followed manual review.

## G, intervention synthesis

Eight of twelve circuit excerpts support a phase intervention, with eight successful independent state-vector checks. The four abstentions include more varied logic. All eight successes are conventional Bell or GHZ circuits. The normalization mistake in G05 documentation escaped the method. These are designed control experiments. No naturally occurring preparation error was demonstrated in the eight G examples. See [mechanisms and limitations](CIRCUITS.md).

## Reproducibility and comparison

[Audit data](../runs/20261225-phase-xi/audit.json) use separate subprocesses with seeds 0 to 15. CPU seconds exclude startup, include the complete batch and do not price human review. For B, median Phase X, first and revised CPU times were 0.103, 0.041 and 0.107 seconds. For R they were 0.203, 0.056 and 0.109 seconds. The R transfer took about 0.45 seconds elapsed including startup and all three methods together. The G scan took about 0.15 seconds elapsed. Environment-dependent measurements. No expert timing, investigation savings or repair-regression rates are inferred. Development and review were unblinded after each freeze.

    export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=4
    python -m phase11.reason phase11/blind.json
    python -m phase11.transfer phase11/fresh.json
    python -m phase11.circuits phase11/gates.json
    python -m phase11.dense phase11/gates.json runs/20261225-phase-xi/gate_predictions.json
    python -m phase11.audit
    python -m phase11.extension

[MorphQ](https://ieeexplore.ieee.org/document/10172716/) studies metamorphic testing of quantum platforms. Here the object is the scientific interpretation of a statistic and the physical distinction lost at measurement. Counterexample testing, Clifford propagation and compiler comparison all have established precedents. The next meaningful test uses complete, independently selected workflows with a specified scientific target, captures the actual compiled and measured support, and evaluates the intervention under concealed reference decisions.
