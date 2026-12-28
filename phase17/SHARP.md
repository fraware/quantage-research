# What two recorded GHZ statistics identify

The summaries are the total probability P of the two constant words in the computational basis and the **signed** expectation X of the product of all Pauli X measurements. Write R = |X|. Each shot sees one setting. We use a common prepared density matrix on N ≥ 2 qubits and calibrated projective measurements. Additional information, including the rest of the two histograms, changes the problem.

## The exact compatible interval

The larger overlap F with the two GHZ projectors of relative signs +1 and −1 obeys

    max(P/2, P + (R−1)/2) ≤ F ≤ min(P, (1+R)/2).

These are squared overlaps for pure states. The target excludes other relative phases. A measurement of the absolute parity alone retains this interval and loses the ability to identify a sign.

To prove exactness, use the basis (|s⟩ ± |complement(s)⟩)/√2 indexed by one representative of each complementary pair. The constant-word projector selects the two endpoint basis vectors. Global X has eigenvalues ±1 according to sign. Both observables and both target projectors are diagonal in this basis. Discarding coherences in this basis leaves all four expectations unchanged.

Record the two endpoint populations and aggregate the remaining populations by sign. This is a two-by-two probability table with row sums P and 1−P and column sums (1±X)/2. F is the larger entry in the first row. The largest entry is at least half the row sum. The column of mass (1+R)/2 must receive at least (1+R)/2 − (1−P) from this row. The row mass and the larger column mass separately bound F from above.

For **each** allowed F, assign F to the endpoint entry in the larger column and P−F to the other. The second row consists of the two remaining column masses. All entries are nonnegative by the interval conditions. Place the second row on any one nonconstant complementary pair. The resulting mixture realizes the target statistics and the chosen F. This works even at X = 0, where either sign is admissible.

[Sharp.lean](../formal/Sharp.lean) encodes P = p/m, X = x/m and F = f/(2m) for positive integer m. All four entries use denominator 2m. The theorem `sharp` proves both directions, `realize` constructs the table and `endpoints` proves the interval is nonempty throughout the admissible domain. The basis argument and arbitrary real-valued version above are mathematical proofs outside Lean. Arbitrary rational entries admit a common denominator after rescaling.

## Finite shots with simultaneous coverage

Let n > 0 be the fixed number of shots **per setting**. Let Z count constant words, and B count positive global X outcomes. Write P̂ = Z/n and X̂ = 2B/n−1. For ε > 0 let L and U denote the lower and upper functions in the interval above. Report

    [max(0,L(P̂,X̂)−2ε), min(1,U(P̂,X̂)+ε)].

On the joint event |P̂−P| ≤ ε and |X̂−X| ≤ 2ε this contains F. The lower function is the maximum of terms moving at most ε/2 and 2ε. The upper function is the minimum of terms moving at most ε. This simultaneous guarantee already covers choosing the larger sign from the data in the expression for the interval. It does not assert a separately estimated sign is correct.

For the rational model choose m large enough that a = mP, b = m(1+X)/2 and d = nmε are integers. The theorem `enclose` uses scale nm, true numerators np, nx, nf and empirical numerators mZ and m(2B−n). For each setting assume independent identically distributed Bernoulli shots. No assumptions on dependence across settings enter the union bound.

For numerator a, a success has weight a and a failure has weight m−a. Their centered increments are m−a and −a. With n remaining shots and current centered numerator t, `bad` sums weights of paths ending strictly outside [−d,d]. The theorem `finiteTail` proves by induction

    4d² bad(m,a,d,n,t) ≤ mⁿ (4t² + n m²).

The linear cross terms cancel, and the per-step slack is proportional to (m−2a)². The theorem `joint` sums the two bounds at t = 0. Dividing by 4d²mⁿ and applying the union bound yields miscoverage at most 1/(2nε²). For example n = 4000 per setting and ε = 1/20 give at least 95% coverage with lower margin 0.10 and upper margin 0.05. This conservative guarantee is separate from the exponential bound used in Phase XVI.

The symbolic path count avoids compiled enumeration. The probability interpretation of the path recursion, union step, and division by positive denominators are written arguments. For real Bernoulli parameters a direct second-moment proof yields the same bound, since each Bernoulli variance is at most 1/4. The assumptions exclude drift within a setting, postselected shot counts and unaccounted readout error.

## How much entanglement is forced?

Consider the minimum weight of the unrestricted component in a decomposition of a compatible state into a biseparable component and an unrestricted component. Optimize over **all states** sharing the summaries. This differs from computing a particular state's optimal decomposition. For N ≥ 3 the minimum is

    u = max(0, 2P+R−2).

For N = 2 add l = max(0,R−2P). The extra facet is essential. For instance P = 0 and R = 1 forces maximal weight at N = 2 and admits a biseparable state at N ≥ 3.

**Lower bound.** Choose the sign of X to orient the observed parity positively. A GHZ projector has overlap at most 1/2 on any biseparable state by its equal Schmidt coefficients across every nontrivial cut and convexity. The interval forces 2P+R ≤ 2 on those states. At N = 2 apply a bit flip on one site, preserving parity and exchanging P with 1−P. This also forces R ≤ 2P. The unrestricted component exceeds either linear bound by at most one per unit mass. The two positive excesses never coexist since R ≤ 1.

**Attainment.** The following five vertices have explicit physical realizations. A one-site cat means a plus state. Reverse parity by a local Z as necessary.

| (P,R) | Preparation | Status |
|---|---|---|
| (0,0) | Nonconstant computational word | Product |
| (1,0) | All zeros | Product |
| (1/2,1) | Product of two balanced cats on a nontrivial cut | Biseparable |
| (0,1) | Positive cat on words 01 and 10 on two sites, with plus on each remaining site | Biseparable for N ≥ 3, Bell for N = 2 |
| (1,1) | Positive GHZ | Genuinely multipartite for N ≥ 3, Bell for N = 2 |

In that order take weights 1−R−e, e, R−u−l, l, u with e = P−(R+u−l)/2. The entries are nonnegative, sum to one and match both summaries. [Weight.lean](../formal/Weight.lean) proves the necessary weight inequality under the compressed splitting constraints and verifies the explicit mixture, including the two-site exception. The physical vertex assignments, Schmidt argument and reduction remain outside Lean.

## Extension to k groups, on paper

For 2 ≤ k ≤ N use mixtures of products across k nonempty groups, allowing different partitions between terms. Set c = 2^(1−k). The exact compatible region is

    P + (1−c)R ≤ 1,   with the extra condition P ≥ cR when k = N.

To see necessity for a product across groups, let aᵢ,bᵢ be a group's constant-word probabilities, sᵢ = aᵢ+bᵢ and yᵢ = 2√(aᵢ bᵢ). Each complementary pair bounds its real parity contribution in magnitude by its mass. Treating the constant pair separately bounds the local absolute parity by yᵢ+1−sᵢ. Thus R ≤ ∏yᵢ + 1−∏sᵢ, by expanding the product and using yᵢ ≤ sᵢ in every term involving a factor 1−sᵢ. In the expansion of ∏sᵢ, the constant terms sum to P. The remaining terms come in complementary pairs, each contributing at least 2∏√(aᵢ bᵢ). Hence P ≤ ∏sᵢ−(1−c)∏yᵢ. Combining proves the upper inequality. For k = N every sᵢ = 1, and the two constant terms give P ≥ c∏yᵢ ≥ cR. Convexity extends both bounds to mixtures.

Replace the middle vertex by (c,1), using k balanced cats. The (0,1) vertex is a product across at least k groups whenever k < N. With

    U = max(0,(P−1+(1−c)R)/(1−c)),
    V = max(0,R−P/c),
    E = P−U−c(R−U−V),

use weights 1−R−E, E, R−U−V, V, U. In the upper violation region V = 0 and E = 1−R. In the lower region U = E = 0. Otherwise U = V = 0 and 0 ≤ E ≤ 1−R. In all cases U+V ≤ R. This proves sufficiency and the exact minimum unrestricted weight U for k < N and U+V for k = N, since each defining inequality supplies the matching lower bound after dividing by its largest possible violation. The prefix “lower region” refers to P < cR even when it is admissible.

## Prior results and reproduction

[Tóth and Gühne, Eq. (48)](https://arxiv.org/pdf/quant-ph/0501020) already establish the positive-sign lower witness. Optimizing over sign yields P+(R−1)/2. [Lu et al., Appendix A](https://doi.org/10.1103/PhysRevX.8.021072) give the optimizable k-separability witness. Choosing the intersection of its two bounds gives the upper facet above. The table reduction uses elementary marginal constraints. The work here supplies explicit constructions, exact minimum-weight interpretations and checked arithmetic. No historical priority claim is made.

From the repository root use the workflow's Lean installation.

    lean formal/Sharp.lean
    lean formal/Weight.lean

Both files use Std. The ending commands report theorem dependencies. The following independent Python 3 checks enumerate all compatible four-cell rational tables via their first cell, inspect both vertex classifications and compare the tail guarantee with binomial sums. Expected counts are 6,390 coordinate triples, 12,780 vertex checks and 93,700 tails.

```python
from itertools import product
from math import comb

count = weight = tails = 0
for m in range(1, 21):
    for p, x in product(range(m+1), range(-m, m+1)):
        r = abs(x)
        states = set()
        for ep in range(2*p+1):
            em = 2*p-ep
            op, om = m+x-ep, m-x-em
            if min(op, om) >= 0:
                states.add(max(em, ep))
        assert states == set(range(max(p, 2*p+r-m), min(2*p, m+r)+1))
        count += 1
        for pair in [False, True]:
            u, l = max(0, 2*p+r-2*m), max(0, r-2*p)
            e = 2*p-r-u+l
            w = [2*(m-r)-e, e, 2*(r-u-l), 2*l, 2*u]
            assert min(w) >= 0 and sum(w) == 2*m
            assert 2*e+w[2]+2*w[4] == 4*p and sum(w[2:]) == 2*r
            assert w[4]+pair*w[3] == 2*(u+pair*l)
            weight += 1
for m in range(1, 11):
    for a, n in product(range(m+1), range(1, 21)):
        for d in range(n*m+1):
            tail = sum(comb(n,k)*a**k*(m-a)**(n-k)
                       for k in range(n+1) if abs(k*m-n*a) > d)
            assert 4*d*d*tail <= m**n*n*m*m
            tails += 1
print(count, weight, tails)
```

## What is lost by discarding the Z histogram?

Suppose all Z word probabilities q are available along with signed X parity. For each complementary pair i,j the real coherence contribution lies in [−b,b] for b = 2√(qᵢ qⱼ). This is necessary by the principal minor and sufficient by taking a real two-by-two block with these diagonals and half that contribution off diagonal. Independent blocks preserve every Z probability. Let A be the endpoint b and B the sum of all remaining b. Compatibility is exactly R ≤ A+B. The absolute endpoint contribution ranges sharply over

    [max(0,R−B), min(A,R+B)].

Indeed orient the endpoint contribution to the sign of X. The remaining signed difference has magnitude at most B and is distributed proportionally across the other blocks, taking zero when B=0. Add P and divide by two to obtain the fidelity interval. This written extension concerns the complete Z histogram and only one X statistic. The full X histogram could constrain it further.

[Exact population example](histogram.py). Put 2/5 on each of 000 and 111, and use X parity 3/10. Splitting the remainder equally across 001 and 110 permits fidelity from 9/20 to 13/20. Moving it all to 001 forces fidelity 11/20, certifying genuine entanglement. Both examples have identical two summaries. The script uses rational outward rounding of radicals with an abstention on unresolved compatibility. The population calculation must not be used as a finite-shot interval. In particular a zero observed count does not prove a zero cell probability.
