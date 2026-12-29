# What average layer scale misses

This is a post-review mathematical development, with no prospective discovery credit. [J04](https://github.com/irfadox/QuantComp/blob/43e43e766bc37088f281a4bc9d37e8ae5210669d/layerwise_zne.py) motivates the question. [Layerwise Richardson extrapolation](https://arxiv.org/abs/2402.04000) already studies multivariate cancellation. The exact restriction explored here is an odd fold count on every layer with a fixed mean-scale budget and deliberately nonuniform exposures. No priority claim is made.

## A discrepancy in the estimand

For the two-layer example, requested means 1, 3 and 5 give (1,1), (5,1) and (7,3). Linear least squares in the mean at zero has weights 13/12, 1/3 and −5/12. Their weighted layer vector is (−1/6,1/6). For an affine response a+b x₁+c x₂, the resulting intercept is a+(c−b)/6. No increase in shot count removes this term. The supplied example is a variational optimization and its actual response is unknown. This calculation identifies a limitation of the estimator even under affine response. It establishes no numerical error for that particular Hamiltonian.

There is also a single-layer division by zero for nontrivial scales. [The narrow patch](J04-single.patch) retains the original multi-layer design and uses uniform folding when no layer contrast exists. It preserves the extrapolation caveat. The following alternative changes the design and needs a fresh campaign.

## Quadratic design

For L ≥ 2 fix v with floor(L/2) leading +1 entries, the same number of trailing −1 entries and a zero in the middle for odd L. Set x = s·1 + t v. Require all scales positive odd, mean s in [1,5], and t ≠ 0 on every nonbaseline profile. Opposite orientations are permitted. Every polynomial response of total degree ≤ 2 restricts to

    g(s,t) = a + b s + c t + d s² + e st + f t².

The following signed combination returns a. Divide all weights by 48. A dash omits the point.

| s | t | Six | Reflection symmetric |
|---:|---:|---:|---:|
| 1 | 0 | 90 | 90 |
| 3 | 2 | −30 | −30 |
| 3 | −2 | −30 | −30 |
| 5 | 2 | 4 | 2 |
| 5 | −2 | — | 2 |
| 5 | 4 | 6 | 7 |
| 5 | −4 | 8 | 7 |

The total weights at means 1,3,5 are 15/8, −5/4, 3/8. Each group has zero signed first contrast moment. The second contrast moments sum to −5 + 5 = 0. This proves cancellation for arbitrary L, including all cross terms. With one layer merge equal points and use uniform quadratic Richardson. [Profiles.lean](../formal/Profiles.lean) checks integer-scaled arithmetic and the dual inequality. The pullback, continuous range argument and support classification are on paper.

## Optimality and minimum support

Consider linear extrapolators exact on all quadratics. The test polynomial h(s) = (s−3)²−2 is bounded by 2 in absolute value over [1,5] and equals 7 at zero. Thus total absolute weight is at least 7/2 even for general profiles in this mean range. Both rules attain equality. For independent observations of common variance with freely divisible shot allocations the optimal allocation is proportional to absolute weight by Cauchy–Schwarz. This yields a variance multiplier 49/4 relative to the same number of direct observations. Gate cost, optimizer cost, covariance and higher orders are separate concerns.

Equality forces every nonzero weight to use s=1,3,5 with signs +,−,+, respectively. Matching the first three scalar moments uniquely yields the totals above. At one the only possible profile is uniform. In the fixed contrast family, the t and st equations force each remaining group to average t to zero. At three, nonzero even contrast and positivity allow only ±2. Both are necessary. At five the conditional second moment must be 40/3. Two points of opposite signs a,b with mean zero have second moment −ab, one of 4,8,16 for the allowed contrasts. At least three are needed. Hence six is minimum support among optimal rules in this family. Reflection symmetry forces all four nonzero contrasts at five, giving seven. Requiring early layers always more exposed precludes optimality here. Removing the nonuniform restriction admits three uniform profiles with the same absolute weight.

## Controls

[Replay](profiles.py) checks 13,024 linear and quadratic moments for L=1…32. In a separate synthetic fixed-observable model with response (1−u)^x₁ (1−3u)^x₂, the six-profile bias at u=0.001 is −2.409×10⁻⁷ versus −3.678×10⁻⁴ for the original linear fit. Uniform quadratic extrapolation does better at −1.592×10⁻⁷ and wins at all four tested strengths. These are deterministic biases, with no matched time, hardware execution, optimizer comparison or finite-shot performance claim. High individual exposure reaches nine. Validate the response expansion, realized post-transpilation scales and downstream observable before deployment.
