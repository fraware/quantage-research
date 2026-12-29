# Phase XIX · Preparation review and conditional discrimination

**Decision. Keep fresh implementations sealed.** The internal qualification failed. The scientific result of this cycle is a stronger understanding of which experiments remain informative when the measurement law changes.

## 1. What the investigator missed

The [protocol](protocol.md) and [input manifest](freeze.sha256) were recorded at ef9273c46699df447c8af8f1985f6444c96368e4. The investigator was frozen at 125a012c3ada1ff2618723aec5f4cddfe7605524. All 59 cases were spent. The two isolated model readers shared a model family. Their [agreement on 58 files](../../xix/review.json) includes absent and unresolved claims. They proposed three failures. Only H05 was flagged as a contradiction by the frozen investigator. Two require semantic qualification, and the readers differed on the dimensional fallback G01. No prospective score follows.

[Adjudication](../../xix/REVIEW.md) found that H04 has concurrence |cos(x₀) sin(x₁)| on two sites. A claim of universal entanglement fails, while capability holds. G07 yields an exact pair at width two and a globally entangled state with separable pair marginals above two. A post-review [screen](../../xix/pairs.json) found the boundary yet also flagged G04, a correct use of “generalized Bell state” backed by an explicit GHZ equation. Rewriting all such routines would damage correct science. No new implementation was opened, no edit was applied to candidates and no prospective workflow repair was established.

## 2. Arbitrary copy budgets

Under the [four ideal hypotheses](../../core/ADAPTIVE.md), uniform prior, fresh copies and site-wise X/Z settings chosen before each shot, optimal causal error is 2^(−h) − 4^(−h)/4. [AllCopies](../../formal/AllCopies.lean) quantifies over outcome-dependent trees, gives an explicit attaining policy and proves seven linear invariants simultaneously. [Reduction](../../formal/Reduction.lean) checks the finite table, spectator-bit fibers and finite mixtures of policies. [FixedCount](../../formal/FixedCount.lean) minimizes the fixed formula. [FixedRisk](../../formal/FixedRisk.lean) derives the lower bound and attaining repeated XZZ setting for each all-X count. [FixedBayes](../../formal/FixedBayes.lean) connects it to the grouped likelihood recursion with maximum-likelihood terminal decision. Use floor(2h/3) all-X shots. The scale of the fixed numerator is 4 × 4^h. The causal numerator uses 4 × 8^h.

The mathematical model starts at classical outcome likelihoods. Derivation from quantum amplitudes, the identification of wide physical policies with uniformly seeded reduced policies, and reordering fixed shots and grouping proportional rows remain written arguments. [Independent code](../../xix/compression.py) checks every grouped non-XXX row against the eighths table and 12,870 schedule multisets through eight shots against the full integer likelihood product. Theorems do not establish device behavior.

## 3. What survives drift

The [general result](../../xix/GENERAL.md) identifies asymptotic minimax success with a weighted fractional packing over sets of labels admitting a common observation law at every permitted setting. This uses a private terminal coin, finite alphabets and convex compact conditional uncertainty sets. A fixed sequence already achieves the limit. Adaptation still has finite-sample value. [References and proof](../../xix/PRIOR.md) discuss prior work. No priority claim.

| Conditional TV radius around the ideal law | Limiting minimax error, uniform prior |
|---|---:|
| [0, 1/4) | 0 |
| [1/4, 3/8) | 1/2 |
| [3/8, 5/12) | 5/8 |
| [5/12, 1] | 3/4 |

The full menu and XXX/XZZ have the same limits. [Exact certificates](../../xix/limit.json) include 300 centers, dual events and matching packing/covering values. The [independent checker](../../xix/verify.py) also compares 4,800 finite worst-case backups to exhaustive enumeration. These mathematical results are outside Lean.

For three sites, prior weights 4:2:1:1, independent 10% replacement by D and 5% common output flip, add conditional TV radius 1/256 per shot. At four shots the [selected adaptive policy](../../xix/robust.json) has exact worst average error about 13.9573%. The best fixed nominal error is 15.8830%, a lower bound for robust fixed designs. Even with only global XXX and ZZZ, the corresponding values are 15.0383% and 16.0868%. The positive gap certifies a robust advantage. The nominally chosen adaptive policy need not be robust optimal. With ZZZ alone there is no gap, and a separate ideal two-setting stress at radius 1/16 is inconclusive.

## 4. Physical and external evidence

[Parity under correlated readout](../../xix/HARDWARE.md) gives a sharp binary obstruction. Under per-input bit flip marginals fᵢ,gᵢ with fᵢ+gᵢ ≤ 1 and arbitrary joint dependence, the minimum TV distance between observed even and uniform inputs is max(0,1−Σᵢ(fᵢ+gᵢ))/2. At or above sum one, an explicit channel erases the phase evidence. The [single-look decision](../../xix/physical.py) bounds false declaration probability conditional on the stated model and an independently supported transfer allowance. The tests use artificial counts. Published fitted rates are stress inputs only. No matched calibration counts, physical execution, expert roster or independent custodian were established. [External trial](../../phase15/CUSTODY.md) remains at 0/24. No external messages, paid calls or QPU jobs. C23 remains reserved.

## Reproduction and follow-up

Use [commands and trust boundaries](../../xix/README.md) and the [workflow](../../.github/workflows/phase11.yml). The negative qualification result is retained. Before any fresh access, obtain independent claim-level labels on spent code with explicit site scope, stage and parameter quantifiers. Requalify the frozen investigator including preservation controls. For hardware, first establish physical basis and preparation support and a bounded transfer from interleaved calibration to science.

[Lean verification log](https://github.com/fraware/quantage-research/actions/runs/52474174212/job/162332750936) at 7f252ea5aa2dde3173b5eefbc5092f2f7033cf90. The initial arithmetic development needed corrections to an unavailable tactic, redundant rewrites and an induction context. The reduction needed removal of a tactic after simplification had closed its goal. The final printed dependencies of exactFixed, exactCausal, tableCorrect, fibers and mixture are subsets of propext, Classical.choice and Quot.sound. These general proofs do not depend on the older native four-copy calculation.
