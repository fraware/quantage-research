# Finite precision and simultaneous identification

Run `python -m unittest phase4.test_noise` from the repository root. Standard library only, Python 3.11+. These are mathematical bounds and software checks. No samples or hardware measurements were used to infer a noise model.

## Response geometry

A target is a nonempty AND support among n labelled binary sites (2 ≤ n ≤ 4096), optionally including mean density as a separate target. All queries are fixed before observing results. Row i prepares only site i in zero and the rest in one, counting from the least significant bit. The API takes normalized **means**, not deficits. The unweighted response vector is the bitwise complement of the support mask. Density responds (n−1)/n on every row.

The minimum maximum-coordinate distance between conjunctions is 1. Every conjunction has a zero coordinate, at distance (n−1)/n from density. A full support attains this bound. Including density therefore gives minimum distance (n−1)/n, despite the smaller distance on some individual coordinates.

For one weighted response, choose row i with probability 2^i/M, M = 2^n−1. The conjunction means are 1−k/M for support masks 1 through M. Their minimum spacing is 1/M. Density gives deficit 1/n. With r = M mod n the resulting minimum spacing is min(r,n−r)/(nM), since M/n lies between 1 and M. The remainder is nonzero. Otherwise the least prime p dividing n is odd, and the order of 2 modulo p divides both n and p−1, which are coprime. Order one is impossible.

For either design let h denote this minimum spacing. At absolute error at most R in each coordinate, identification is guaranteed if 2R < h. At equality the midpoint of a closest pair is compatible with both. This is a sharp impossibility for worst-case bounded errors. The decoder returns a mask or "density" only on a unique match within R. None covers both inconsistency and ambiguity. In the unweighted case each bit is constrained separately, and the empty mask is excluded before testing uniqueness. The decoder never enumerates the target set.

With b fractional bits rounded to nearest, including both endpoints, the absolute rounding bound is 2^(−b−1). The least b satisfying 2^(−b) < h is returned by precision_bits. This is a sufficient uniform bound, not an optimal result for a particular rounding rule. Independently, one rounded response has at most 2^b+1 symbols, so fewer symbols than targets force a collision. Inputs use exact integers or Fraction. Arbitrarily converting a measured float to a Fraction does not recover precision.

## Simultaneous reliability

For L scalar estimates across all identifications, require independent [0,1] observations within each estimate, with the expectation of the sample mean within a known absolute bias B of its ideal value. Dependence across estimates is allowed. No optional stopping, adaptive selection, or reuse of observed estimates to set margins. Let E = B plus the rounding bound, or B alone without rounding. If E ≥ h/2 this certificate cannot guarantee separation. Otherwise use ε = 3(h/2 − E)/4 and decoding radius R = E + ε. Hoeffding's inequality and a union bound give failure probability at most 2L exp(−2N ε²). Choose the least integer k with 2^k > 2L/δ. Since ln 2 < 7/10, N = ceil(7k/(20 ε²)) suffices, using only exact arithmetic. The failure guarantee applies to the whole fixed experiment, conditional on class membership and the assumptions.

```python
from fractions import Fraction
from phase4.noise import decode, gap, trials
h = gap(8, density=True, weighted=False)
N, R = trials(h, 8, Fraction(1, 100))
target = decode(8, [0, 1, 1, 1, 1, 1, 1, 1], R, density=True, weighted=False)
assert (N, R, target) == (36, Fraction(21, 64), 1)
```

For one eight-site identification including density, zero bias, no rounding and δ = 0.01, the unweighted certificate gives 8 × 36 = 288 samples. The weighted certificate gives 82,862,080 samples since h = 1/2040. These are conservative sufficient budgets for stochastic means. A deterministic exact weighted histogram instead requires 255 entries counted with multiplicity. Random row selection must realize the promised distribution. Repeated evaluation on one cached histogram does not supply independent observations. Drift, common trajectory correlations, readout bias, or unknown preparation error may invalidate the bound. No claim concerns unrestricted callbacks, unknown observable classes, or hardware affordability.
