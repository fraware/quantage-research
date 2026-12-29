# A change in the error exponent from adaptive measurements

**Retrospective theorem.** A real failed preparation, two repairs and a dephased control define four known hypotheses. With fresh ideal copies and per-site X/Z measurements, feedback improves the optimal base-two error exponent from **2/3 to 1**, for every register width at least three. This example grew from the H05 development tests. The dephased alternative and the four-hypothesis comparison were added after seeing the case. This is neither a prospective discovery nor a statement about all quantum measurements.

[Controlled sensing](https://arxiv.org/abs/1205.0858) already establishes the possibility of a strict causal advantage for multiple hypotheses. Here the question is what happens for this concrete quantum family, including the exact exponents. No literature priority claim.

## Model

Order sites from zero upward. Fix n ≥ 3 and a uniform prior over four states.

* P is plus on site 0 and zero elsewhere, the original output.
* L is (00 + 01 + 10 − 11)/2 on sites 0 and 1, with zeros elsewhere, the historical local repair.
* C is the positive GHZ state on the entire register, the controlled-Z repair.
* D is the equal incoherent mixture of the two constant words. This tests whether the procedure distinguishes coherence from equal populations.

Each of h independent fresh copies of the same unknown state is measured in a product of X and Z bases, with the entire setting selected before that shot. Outcome zero means the positive eigenvalue. A fixed design chooses all settings before seeing any data. A causal design sees completed shots. Objective is average probability of a wrong label at fixed h. Randomization cannot beat the best deterministic policy since its risk is an average over independent random seeds. No within-shot feedback, joint measurements, drift, preparation error, variable stopping or unmodeled alternatives.

## Why three sites suffice

Sites 2 onward are spectators for P and L. When any spectator uses Z, the measured Z spectators are identical on C and D and all zero on P and L. The remaining X spectators are independent fair coins under every hypothesis, since a Z projection removes GHZ coherence. Keep just one Z spectator. When all spectators use X, retain only their parity. It is fair and independent of the first two outcomes except on C with an all-X setting, where total parity is even. Conditional on the retained parity the omitted strings are uniformly distributed under all four laws. Each reduced action is realizable at any width, and discarded bits add only common randomness. This applies at every history.

## Lower bounds

For two distributions write their overlap as the sum of pointwise minima. Under a uniform four-state prior the Bayes error is at least one quarter of any pair overlap, since the total likelihood minus its largest entry dominates the smaller of either pair. For product laws the overlap is at least the product of the overlaps, by taking minima factorwise.

In the reduced menu the one-shot overlaps in eighths are as follows. The [independent table](decision.py) computes every entry from product, graph and parity probabilities.

| Setting | P,L | C,D | L,D |
|---|---:|---:|---:|
| XXX | 4 | 4 | 8 |
| XXZ | 4 | 8 | 4 |
| XZX | 4 | 8 | 4 |
| XZZ | 4 | 8 | 2 |
| ZXX | 4 | 8 | 4 |
| ZXZ | 4 | 8 | 2 |
| ZZX | 4 | 8 | 4 |
| ZZZ | 4 | 8 | 2 |

For a causal policy P,L still have overlap at least 2⁻ʰ. At each shared history, the parent minimum mass times the conditional overlap lower-bounds the sum of child minima. Induct. Hence causal error is at least 2⁻ʰ/4.

For a fixed schedule with k all-X shots, the C,D pair gives overlap at least 2⁻ᵏ, and L,D gives at least 4⁻⁽ʰ⁻ᵏ⁾. Their maximum is at least 2^(−2h/3). Thus fixed error is at least 2^(−2h/3)/4.

## Matching policies

Use A = XZZ and B = XXX in reduced notation. On A the common outcome 000 has probabilities (1, 1/2, 1/4, 1/4). Outcome 110 occurs only on L. All other supported outcomes identify the pair C,D with equal likelihood. On B, P always has first bit zero, L and D are uniform, and C has even total parity.

**Causal.** Repeat A until the result is nonzero. On 110 choose L. On a C,D result spend all remaining shots on B, choosing C if every parity is even, otherwise D. If only 000 was seen choose P. Unused shots after exact identification may be ignored. The four conditional errors sum to

    2^(-h) + 2·4^(-h) + Σ[j=1..h] 4^(1-j) (3/4) 2^(j-h)
    = 4·2^(-h) − 4^(-h).

Divide by four. This has exponent 1. The [all-horizon certificate](ALL_HORIZONS.md) proves optimality at every horizon under the uniform prior. A separate [LP replay](independent.py) checks 56 decompositions with exact rational arithmetic.

**Fixed.** Use m = h−k copies of A and k copies of B with k nearest to 2h/3. Classify on the A observations as above. If all A outcomes are 000, choose P when all B first bits are zero and L otherwise. When the cat pair is indicated, use the B parities. The L error is 2⁻ʰ. Each of C and D misses the pair with probability 4⁻ᵐ. The extra D error is at most 2⁻ᵏ. Thus fixed error is at most (2⁻ʰ + 2·4⁻ᵐ + 2⁻ᵏ)/4, with exponent 2/3. For the [exact finite optimum](ALL_HORIZONS.md#exact-fixed-designs-at-every-horizon), use floor(2h/3) and full maximum likelihood. Together with the lower bounds these policies prove both optimal exponents. The sandwich also gives the same exponents for fixed positive priors and for worst-case risk, by constant-factor comparison, not the same finite risks.

## Independent finite checks

[Direct computation](experiment.py) uses the source-derived preparations and exact rational amplitudes up to normalization, grouping settings by identical likelihood multisets. [Independent recurrence](decision.py) uses integer likelihoods and enumerates every ordered reduced fixed schedule through four shots. [Lean](../formal/Decision.lean) checks four-shot recursion values using compiled integer evaluation on grouped rows, with compiler trust. The reduction from quantum measurements, Bellman interpretation, exponent proof and correct translation of the table are written or separately replayed. They are outside the Lean theorem.

| Copies | Z only | Best fixed X/Z | Best causal X/Z |
|---:|---:|---:|---:|
| 1 | 1/2 | 7/16 | 7/16 |
| 2 | 3/8 | 9/32 | 15/64 |
| 3 | 5/16 | 23/128 | 31/256 |
| 4 | 9/32 | 27/256 | 63/1024 |

The four-shot comparison is a 5/12 relative reduction in error. It estimates no real-world accuracy. An equal Z histogram alone cannot distinguish C and D. Dropping D or changing the menu changes the decision problem. Width two is reported separately in the replay and is excluded from the exponent theorem.
