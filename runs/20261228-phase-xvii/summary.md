# Phase XVII · What does the entire workflow establish?

**Zero confirmed prospective workflow repairs.** The most consequential result arose in subsequent analysis. A two-layer implementation fits the average scale even when its layer responses differ. In the affine model the residual intercept is one sixth of the difference of the slopes. A constrained six-profile design removes every quadratic term with provably minimum absolute weight. It is not a prospective discovery. Uniform quadratic extrapolation wins the synthetic bias comparison.

## Registration, selection and outcomes

The [protocol](protocol.md) was committed at 97b7a59aa4ab22469c0ba51c1ca6d2926d292f72. No original third-party code was executed. Source search and scoring were automated. The same internal curator collected cases and reviewed them after sealing, blind to the predictions. Pinned texts and license notices were separately fetched and compared. Model training exposure remains unknown. No expert or externally held cases entered the study.

| Study | Freeze | Prediction seal | Selected | Retained | Verified full repairs |
|---|---|---|---:|---:|---:|
| [I](../../phase17/SOURCES.md) | a4ce3e70ba70ebe5ea522413b720ca1ece7b92b6 | c1ad249be75625e19afc9dca2603710a38d04a17 | 15 | 11 | 0 |
| [J](../../phase17/J_SOURCES.md) | 95d4cccd45459fef2dbda653369fa30e5187416e | 703d167dbe5a95c74d1a2537bb48d3245fc75ee5 | 10 | 6 | 0 |

I exhausted eight queries with 480 ranked hits including repeats. [Review](../../phase17/REVIEW.md) retained the original positions after four exclusions. No confirmed GHZ or Bell preparation error was found in the retained builders. Incomplete paths remain unresolved. Sensitivity is unestimated. The [frozen method](../../phase17/scope.py) recovered 18 fully measured paths in five retained files. Seventeen paths contain 32 candidate tests in aggregate. Two paths stopped after measurement. Seven size probes each on I02 and I04 account for 14 paths. This supports neither 18 independent examples nor full workflow coverage. The XVI comparator issued six assertions with one erroneous alert. The methods pose different questions.

In I10 the earlier system tested an intermediate ket at the final state. The new frozen method traced the aliases and returned register through three frames, yet omitted the internal ket on the outer path. [Post-review stage tracing](../../phase17/stages.json) recovered the ket after H with fidelity one, falling to 1/4 at measurement. The final Bell assertion has fidelity one. The gate association uses adjacent comments, rejects repeated sites of execution and is not a general language interpreter. Context, unobserved inputs, alias reassignment and unsupported operations limit completeness.

I02 separately doubles circuit length at each iteration, yielding four copies for three requested. All-zero input masks the difference for the documented layered path. [Native reconstruction](../../phase17/native.py) checks the conditional operator witness and all retained I traces. It does not validate the mapping from arbitrary Python to those traces.

After I review, [J](transfer.md) tested the folding hypothesis. Four queries reached the ten-file cap. The frozen method nominated eight functions and abstained on all eight. Five of those functions are in the retained subset. The remaining files supply no positive diagnosis. Guards, local gates, metadata and heterogeneous loop forms obstruct the free-generator model. [Review](../../phase17/J_REVIEW.md) identified J04's single-layer failure. The [patch and layerwise design](../../phase17/PROFILES.md) are retrospective. The patch passes a pinned-source application and syntax check. The upstream VQE dependencies, optimizer and scientific controls remain unverified. Four exclusions including J10 receive no credit.

## Mathematics and experiments

* [Sharp interval](../../phase17/SHARP.md). Lean verifies the rational cat-table equivalence, endpoint attainment, simultaneous error propagation, weighted Bernoulli tail bound and minimum unrestricted weight for the biseparability model. Quantum reduction, probability interpretation, general k-partition argument and full-histogram extension are written proofs. Independent enumeration checks 28,335 attainable values and 33,344 marginal tail inequalities.
* [Layerwise design](../../phase17/PROFILES.md). Lean verifies scaled moment arithmetic and the dual inequality. Minimum support in the constrained family is a written proof. Separate replay checks 13,024 moments. No novelty or practical superiority claim.
* [Robust discrimination](../../phase17/ROBUST.md). Measured historical IBM Melbourne summaries combined with assumed transfer bounds yield conditional design costs. Under stress the fixed mapping abstains. Geometry-restricted reassignment needs 13,158 shots and unrestricted cyclic routing 3,762, excluding calibration. Neither routing implementation nor the assumed error budgets have been established on Pasqal. Deployment decision is abstention.
* [Independent trial](../../phase17/PILOT.md). Zero of 24 external cases. No consent records, expert results or matched time measurements. Development cases and internal reviews are excluded.

## Reproduction

Run [.github/workflows/phase11.yml](../../.github/workflows/phase11.yml) in its specified environments. From repository root verify freeze.sha256, fold.freeze and retained.sha256 in this directory. The two results manifests include the hashes of full internal draws. Only entries under runs/ are distributed there. To recreate sealed outputs on full draws use python -m phase17.seal phase17/raw.json and python -m phase17.folding phase17/j_raw.json. For public subset replay run python -m phase17.audit and python -m phase17.transfer. Preserve original IDs. Deterministic routines use no random seeds. The CI artifacts record installed versions. The Qiskit check reconstructs operations from sealed data only. The prospective pilot and all hardware runs remain outside CI.
