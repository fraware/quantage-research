# What marginal calibration guarantees for a global parity experiment

**P6 remains blocked.** No new device observations, verified local controls or matched joint detector counts were obtained. This is a retrospective stress calculation and a mathematical bound for a restricted binary subproblem. No priority claim.

## Experimental evidence and exclusions

[Muratori et al., arXiv:2611.25131](https://arxiv.org/abs/2611.25131), Eqs. 1 and 9, Table II and Fig. 9, describe global Rydberg controls, computational readout and 14,180 shots on Pasqal Fresnel. Their two pair-dynamics fits on different days give false-positive and false-negative parameters (0.028, 0.151) for dyn_5 and (0.054, 0.004) for dyn_6. These point estimates come from a dynamical fit assuming factorized detection. They do not measure conditional multi-site error rates, bound drift, or separate every preparation contribution. We extrapolate each pair only as a hypothetical stress input.

[Published raw IBM data](https://zenodo.org/records/20768087) include repetition-code shots and contemporaneous device calibration. The [archive description](https://github.com/Samuelstein1224/calibration-conditioned-decoding/blob/main/experiment_data/README.md) does not establish a matched sweep over all basis inputs on the target register. [Geller and Sun](https://arxiv.org/abs/2001.09980) report correlated IBM calibration summaries already used in Phase XVII. Neither source supplies a Fresnel response kernel. No raw target counts were inferred from rounded fits or imported from these archives.

## Sharp one-shot limit with correlated readout

Assume ideal measurement of every site in X, width n ≥ 2. Positive GHZ gives the uniform even-parity law E and the incoherent mixture gives U = (E + O)/2, where O is uniform on odd words. Use the same classical response K for both. Conditional on **each entire ideal input** x, bit i flips with probability fᵢ if xᵢ = 0 and gᵢ if xᵢ = 1. Assume fᵢ + gᵢ ≤ 1 and allow arbitrary dependence among flips. Write S = Σᵢ(fᵢ + gᵢ). Then

    min_K TV(EK, UK) = max(0, 1 − S)/2.

With equal priors, the optimal worst-case error for a single shot is (1 − max(0,1 − S)/2)/2. Decide GHZ on even output for S < 1 and guess uniformly otherwise.

**Lower bound.** Under each of E and O every bit is fair. A union bound limits a parity change to S/2 under either law. Consequently the probability of even output differs by at least 1 − S between EK and OK. The difference halves for EK and UK.

**Attainment for S ≤ 1.** On input x, flip exactly bit i with probability eᵢ(xᵢ), where eᵢ(0) = fᵢ and eᵢ(1) = gᵢ. Otherwise retain x. These mutually exclusive probabilities sum to at most S. At output y the signed mass EK − OK equals

    (−1)^parity(y) · 2^(1−n) · [1 − Σᵢ eᵢ(yᵢ) − Σᵢ eᵢ(1−yᵢ)].

The bracket equals 1 − S everywhere, attaining the bound.

**Attainment for S ≥ 1.** Put sᵢ = fᵢ + gᵢ and rᵢ = sᵢ/S. Select exactly one index i with probability rᵢ and replace its bit by a fresh Bernoulli(fᵢ/sᵢ) draw independent of all inputs. Indices with sᵢ = 0 are never selected. For each unselected j with rⱼ < 1, use independent flips with probabilities

    (fⱼ, gⱼ) · (1 − 1/S)/(1 − rⱼ).

The two probabilities sum to (sⱼ − rⱼ)/(1 − rⱼ) ≤ 1. Averaging over the selected index gives the required marginals. Conditional on the selected index, all other ideal bits are jointly uniform under E and O. Thus the output laws coincide. Repeated independent uses of this channel on all-X measurements remain indistinguishable. For the Phase XVIII product X/Z menu, every setting containing Z already gives identical ideal laws for this pair.

## Stress replay

| Hypothetical fit | Width | Minimum TV | Worst-case optimal error |
|---|---:|---:|---:|
| dyn_5 | 3 | 0.2315 | 0.38425 |
| dyn_5 | 5 | 0.0525 | 0.47375 |
| dyn_5 | 6 | 0 | 0.5 |
| dyn_6 | 3 | 0.413 | 0.2935 |
| dyn_6 | 17 | 0.007 | 0.4965 |
| dyn_6 | 18 | 0 | 0.5 |

Reproduce the table in Python 3.12 using standard-library exact arithmetic without sampling.

```python
from fractions import Fraction
for fp, fn, widths in [(28,151,[3,5,6]), (54,4,[3,17,18])]:
    for n in widths:
        tv = max(Fraction(0), (1 - n*Fraction(fp+fn,1000))/2)
        print(n, float(tv), float((1-tv)/2))
```

The following independent direct enumeration checks the two constructions on unequal site errors and the S = 1 boundary. All fractions below are exact.

```python
from fractions import Fraction as F
from itertools import product
from math import prod

def verify(pairs):
    rates = [(F(a,10), F(b,10)) for a,b in pairs]
    n = len(rates)
    words = list(product(range(2),repeat=n))
    s = list(map(sum,rates))
    S = sum(s)
    def kernel(x,y):
        changed = [i for i in range(n) if x[i] != y[i]]
        if S <= 1:
            if not changed:
                return 1 - sum(row[bit] for row,bit in zip(rates,x))
            return rates[changed[0]][x[changed[0]]] if len(changed)==1 else F(0)
        def term(i):
            def factor(j):
                if j == i:
                    return rates[i][1-y[i]]/s[i]
                e = rates[j][x[j]]*(S-1)/(S-s[j])
                return e if x[j]!=y[j] else 1-e
            return s[i]/S*prod(factor(j) for j in range(n))
        return sum(term(i) for i in range(n) if s[i])
    signed = [F(0)]*len(words)
    for x in words:
        row = [kernel(x,y) for y in words]
        assert min(row)>=0 and sum(row)==1
        for i in range(n):
            assert sum(p for p,y in zip(row,words) if x[i]!=y[i]) == rates[i][x[i]]
        for k,p in enumerate(row):
            signed[k] += (-1)**sum(x)*p
    assert sum(map(abs,signed))/2**(n+1)==max(0,1-S)/2

for rates in [[(0,0),(0,0)],[(1,2),(0,1),(3,1)],[(0,0),(6,4)],
              [(2,4),(1,3)],[(7,2),(0,0),(2,2)],[(9,1),(0,10)]]:
    verify(rates)
```

## Physical gate

[Pasqal's Fresnel documentation](https://docs.pasqal.com/cloud/fresnel-job/) specifies channel and layout checks. [Pulser's SPAM documentation](https://docs.pasqal.com/pulser/v1.4.0/tutorials/spam/) describes recapture errors. Before deployment verify the actual device specification, calibrated geometry and the implemented global basis rotation including residual interactions. A global control alone does not establish site-selective XZZ access. Keep the two-hypothesis experiment separate from four-state identification.

For the binary task, calibrate the parity event directly on randomized uniform even and odd physical preparations if those preparations are feasible. Retain the requested word, site ordering, raw joint output, shot chronology, loading exclusions, pulse and layout identifiers. Interleave both classes with science shots. Bound preparation, rotation and temporal transfer independently, then require a positive simultaneous lower bound on even-event separation after those allowances. This avoids assuming spectator-independent marginals. If the device cannot generate those ensembles or bound the transfer to coherent science states, abstain. A full input sweep or additional structural assumptions are needed to infer arbitrary conditional channels.

## Conditional finite-shot decision

[physical.py](physical.py) implements a single-look test. Predeclare two randomized reference ensembles E and O, even and odd uniform physical inputs to the readout, plus one science source known to be either C or D. Fix all three sample sizes, randomize interleaving independently of outcomes, and specify a binary response on every attempt including failures. Use no optional exclusions. For block j write μⱼ for the realized average of the conditional expectations of that response. Require independent justification of the transfer assumption

    |μ_science − μ_E| ≤ t under C,
    |μ_science − (μ_E+μ_O)/2| ≤ t under D.

This assumption absorbs preparation, basis change, timing and detector differences. It cannot be inferred from these counts alone. For a common radius r satisfying 2 nⱼ r² ≥ 7, conditional Hoeffding bounds and a union bound put all three empirical rates within r of these averages except on a set of probability at most 6 exp(−7) < 0.01. The proof uses the bounded conditional indicator argument of [PRIOR.md](PRIOR.md). Under either hypothesis, the observed science rate must then lie within 2r+t of the corresponding observed reference prediction. Accept a label only when the two intervals are strictly separated in the expected direction and that label alone fits. Otherwise defer. This bounds the unconditional probability of an incorrect declaration, without conditioning on acceptance. If transfer is itself estimated at failure probability α, add α to the budget.

[Software controls](physical.json) use 1,400 attempts per block, r = 0.05 and t = 0.02 as hypothetical inputs. They exercise both declarations, overlap, model failure and insufficient count. No device readiness, measured calibration or power guarantee is implied.
