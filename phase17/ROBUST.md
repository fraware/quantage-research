# Which readout correlations destroy vacuum discrimination?

**Status.** Historical calibration stress test and a prospective decision rule. No new shots, matched-device measurement, raw calibration records, observed detector drift or verified routing implementation. The counts below are design budgets, never observations. Run `python -m phase17.robust | diff phase17/robust.json -` at the repository root with Python 3.12. All decisions use fractions. The replay has no random seed.

## Experimental inputs and exclusions

[Geller and Sun](https://arxiv.org/pdf/2001.09980) measured the eight-qubit C8 register on IBM Melbourne on 4 March 2020. Equation 18 defines the entrywise maximum norm. Table VII reports five families of single-site transition matrices. Table III bounds the discrepancy of each product approximation from the **measured joint** transition matrix. The five reported maxima are 0.067, 0.081, 0.069, 0.068 and 0.056. The replay uses the zero-output rows ordered Q14 down to Q7, with the input bit selecting the column. These tables concern superconducting hardware. The separate May measurements in Appendix C concern model accuracy and do not establish drift of individual response cells.

Let the true word be x. For each of the five models multiply the corresponding eight reported zero-output probabilities, perturbing every factor outward by 0.001. Subtract or add the reported maximum error enlarged by 0.001, clip to [0,1] and intersect all five intervals. The result encloses the *empirical* joint all-zero report frequency for preparation x, assuming table entries accurate within the last printed unit. This step uses no independence assumption across sites. The measured residuals include statistical variation as well as model error. Products alone would omit both. No cell-level raw counts were available in those tables.

The science population bounds come from the [Phase XVI design](../phase16/CALIBRATION.md), conservatively rounded to P₀ = 0.532689 and Q₀ = 0.841588. Pairing these with a different platform's historical detector is an explicit counterfactual. It tests a rule against measured heterogeneity and joint residuals. It supplies no calibration for the actual Pasqal layout.

## What permutation averaging buys

Write U(x) for the empirical upper bound. Each product upper bound decreases as a zero is changed to one, and their minimum has the same property. This is a property of the envelope. The unknown response itself need not be monotone.

For any distribution over physical wire permutations, average the resulting upper bounds over the n singleton words. Each permutation reorders those n numbers. Hence their arithmetic mean lower-bounds the worst averaged upper bound over nonzero words. Uniform random cyclic shifts send every singleton uniformly over all sites. For any nonzero word choose a singleton in its support. Every shift preserves containment, making the singleton bound sufficient. The mean is thus the minimax value **for this envelope over wire permutations**. More generally, uniform randomization over any finite subgroup attains the largest singleton orbit mean by the same argument. The proof does not claim optimality over channels consistent with additional joint constraints or other statistics.

The replay checks all 255 nonzero words. The fixed worst upper bound is 0.3252493 approximately. Eight shifts reduce this to 0.1411183. Prior work on qubit symmetrization includes [Maksymov et al.](https://arxiv.org/abs/2301.07233). Here the objective is worst-case false vacuum response.

The [eight-site geometry](../phase12/continuous.py) has just two distance-preserving permutations. The reflection exchanges three pairs of sites and fixes two. Both preserve the checkerboard target. Exhaustive search over 8! assignments leaves 420 distinct orbit partitions. With freely assignable historical response channels the best reflection envelope is about 0.208011. This is a restricted geometric benchmark. A real device fixes its own response map. Cyclic shifts generally change the geometry. Even reflection needs actual physical reassignment, a validated preparation symmetry or a bound on the resulting perturbation. Relabelling recorded strings leaves the vacuum event invariant and achieves no improvement.

## Sampling and transport conditions

1. Treat the reported 32k samples as at least 32,000 fixed trials per intended word. For a binary zero-report sequence, conditional Hoeffding bounds its empirical frequency against the average predictable probability. The union over two tails and 256 cells costs at most 512 exp(−2 × 32000 × 0.014²) < 0.01. No independence across different cells is needed. This is a prospective coverage statement for a fixed calibration protocol and register. It assumes valid, unselected shot counts and honest reporting. These conditions have not been independently audited. The uncertainty applies to the joint matrix once, even though several summaries constrain it. Choosing a permutation after simultaneous coverage incurs no additional union penalty.
2. Bound trace distance of calibration preparations from their intended basis states by e. Assume the historical detector's mean response on each ideal basis state differs from the current conditional response by at most h at every science trial. Bounds must cover context changes and temporal dependence. Set a = max(0, empirical lower vacuum response − 0.014 − e − h) and b = min(1, averaged nonzero envelope + 0.014 + e + h). Historical state-preparation and measurement errors are confounded. e and h need external justification. In particular historical hardware transfer has no such justification here.
3. Assume a classical conditional response on the measured basis or a validated dephasing step. Coherent off-diagonal effects, loss and conditioning on successful loading need separate bounds. The choice of phase and permutation must be fresh and independent of the intended pre-readout word. The same underlying response map must apply across those permutations, up to a total event discrepancy t including any routing and context error. Allow arbitrary within-shot correlations. Bound science state trace error by s. In each trial conditional on prior pairs require true vacuum probability at most P = P₀ + s under the null or at least Q = Q₀ − s under the alternative.
4. After science shot Xᵢ take a vacuum reference Yᵢ. With cᵢ the pre-science vacuum response, require the conditional reference probability **even given Xᵢ** to differ from cᵢ by at most d, the sum of reference trace error and within-pair detector drift. This excludes unrestricted carryover. No stationary detector or independent trials are assumed. All error inputs are fixed bounds, not fitted point estimates.

## Robust decision

Assume a ≥ b and Q > P. The score is the sample mean of Xᵢ − P Yᵢ. Subtract each trial's conditional mean in time order. The predictable score under the null is bounded above by A = (1−P)b + Pd + t. Under the alternative it is bounded below by B = (Q−P)a − Pd − t. These inequalities hold pathwise because the same cᵢ appears in the two terms. If B ≤ A, abstain.

Reject at or above (A+B)/2 after m prescribed pairs. Conditional Hoeffding applied successively to the 2m centered increments uses squared ranges m(1+P²). Each one-sided science error is at most exp(−m(B−A)² / [2(1+P²)]). Taking m = ceil(2 × 3.22 × (1+P²)/(B−A)²) bounds it below 0.04. Add the calibration failure budget of 0.01. This bound is per hypothesis and presumes all transport bounds are valid. Any estimated nuisance bounds need their own failure allocation. The module checks exponential inequalities by positive Taylor lower sums. It rejects incomplete runs. No optional stopping.

## Sensitivity

Stress assumptions are e = s = reference error = pair drift = 0.005, h = 0.01 and t = 0.002 for routed variants. The large-drift scenario raises h to 0.05 and pair drift to 0.02. Identity uses t = 0 throughout. The final row raises t to 0.05 alone. All perturbations are illustrative. The assignment and perturbation comparisons are exploratory.

| Scenario | Fixed | Best layout reflection | Cyclic |
|---|---:|---:|---:|
| Zero transfer errors | 129,544 | 3,788 | 1,746 |
| Stress | Abstain | 13,158 | 3,762 |
| Large drift | Abstain | Abstain | 42,052 |
| Imprecise routing | Abstain | Abstain | Abstain |

The cyclic stress design has gap 0.0664498 and threshold approximately 0.1192494. Use the exact threshold stored in the replay. The budget comprises 1,881 science shots and 1,881 references. It excludes historical calibration. Fresh full calibration at 32,000 shots per word would consume 8,192,000 further shots. No reduction in calibration cost is established.

**Deployment decision.** Abstain. The historical aggregates support sensitivity analysis. A target run needs independently bounded state preparation, real joint responses on the same layout, time-ordered reference pairs, a validated mapping and drift bounds under the actual schedules. [Phase XVI](../phase16/CONTROLS.md) supplies offline schedules only.
