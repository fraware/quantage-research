# What the joint decision guarantees

The population tested here is the eight-site checkerboard overlap from [the replacement controls](CONTROLS.md). The single-shot observable is a reported vacuum after a uniformly randomized read phase. This experiment is distinct from [the perfect-completeness test](ONESIDED.md).

## Calibration algebra

Use integers with a common probability denominator m. True vacuum mass is p/m. Science responses conditional on vacuum and its complement are c/m and l/m. The vacuum reference response is r/m. The reference must actually prepare vacuum or include a certified adjustment. Assume l ≤ b ≤ c, c ≥ a and |c−r| ≤ d. After multiplying by m² the adjusted expectation is

    p c + (m−p) l − P r.

For p ≤ P it is at most (m−P)b + Pd. For p ≥ Q ≥ P it is at least (Q−P)a − Pd. The separation vanishes as the uncertainty grows. [Calibration.lean](../formal/Calibration.lean) checks both inequalities and a separate second-moment bound. On a uniform list of possible scores with a supplied center on the appropriate side, every midpoint error costs at least a quarter of the squared gap in squared deviation. Thus 80 times the sum of squared deviations strictly below list length times squared gap suffices for error below 5%. The proof does not derive a sampling law or the Bernstein plans in bridge.json.

## Smaller finite experiment at zero drift

Assume the fixed closed-system design, zero control error and zero detector drift. The [enclosure](certificate.json) adds at most 0.032688370475 absolute bias to a null overlap ≤ 0.5 and yields true vacuum ≥ 0.841588064826 for the nominal alternative. Round outward to P = 0.532689 and Q = 0.841588 in probability units. Assume independent shots from fixed laws, independent uniform choice of one of nine phases on each science shot, a shared vacuum response c in [0.8,1] and conditional false vacuum probability ≤ 0.1. Fixed balanced phase blocks, correlated drift or unknown reference error need separate analysis.

Count reported vacua X on 92 science shots and Y on 38 independent reference shots. Reject the null exactly when

    X/92 − 0.485 Y/38 ≥ 0.1875.

The coefficient differs from P in the earlier algebra. This test has its own proof. Partition [0.8,1] into 100 closed intervals [u,v] of length 0.002. Couple each Bernoulli trial by comparing a fresh uniform variable to its probability. Rejection increases in X and decreases in Y. Thus within each interval the null rejection probability is bounded by the independent binomial pair with success probabilities (Pv + 0.1(1−P), u). For alternative nonrejection use (Qu,v). The reference and science endpoints need never be simultaneously physical.

[Corner.lean](../formal/Corner.lean) checks decision monotonicity and all 200 finite integer inequalities via Pascal convolution and compiled native_decide for the exhaustive part. This adds trust in Lean's compiler. [binomial.py](binomial.py) independently enumerates binomial coefficients. Rounded upward, the worst bounds are 0.049282965 and 0.046069523. Coupling, probabilistic interpretation, model translation and device assumptions remain written arguments. The 130-shot plan is sufficient. There is no optimal shot-count claim. It supersedes the conservative 338-shot plan only at the ideal design point.

## Acceptance before use

Archive device, layout, native sampled pulses, register ordering, phase draw, timestamps, raw outcomes and reference preparation for every block. Independently bound per-word false vacuum responses under the actual distribution or supply a justified uniform bound. A vacuum-only calibration does not establish that bound. Bound reference impurity, gain, correlations, dissipation and drift before selecting a rule. Interleave controls and retain held-out calibration checks. Recompute the decision region with all uncertainties and a joint error budget including calibration failure. Abstain on missing evidence, unsupported layout, failed prerequisites or overlapping envelopes. No device records entered this analysis.
