# A one-sided test from a failed fanout

## Claim

Fix the two ideal pure preparations from [Phase XV](../phase15/METHOD.md). Label the site holding the phase first. After removing that phase locally the target ψ is the balanced cat on n sites and the faulty state φ is plus on the first wire times zero on the remaining n−1. Assume n≥2. The acceptance probability on ψ must equal one. On φ the best false acceptance probability is 1/4. The construction uses single-site projective measurements with classical feed-forward.

[OneSided.lean](../formal/OneSided.lean) checks optimality in a real Gram compression, with a concrete exact calculation for all n=2+k. [The earlier numerical replay](../phase15/witness.py) is a separate check at small sizes. There is no hardware or statistical model in this theorem.

## Lower bound

For any accepting effect A, take x=⟨ψ|A|ψ⟩, t=⟨φ|A|φ⟩ and y=Re ⟨ψ|A|φ⟩. Align the two states' global phases for nonnegative real overlap c. Positivity of A and I−A on the real span implies

    y² ≤ x t
    (c−y)² ≤ (1−x)(1−t).

These two inequalities define the relaxation in Lean. The abstract scalar record uses only multiplication by zero and one, subtraction laws, reflexivity and the fact that a nonpositive square forces its argument to vanish. The proof of lower substitutes x=1 into the second inequality to force y=c. Substitution into the first proves t≥c². The theorem attained checks the triple (1,c,c²) satisfies both determinant constraints. For these states c=1/2 by their shared zero branch. For independent copies the overlap is c raised to the number of copies. Applying the same argument to that pair and repeating the test with acceptance only on passing every trial gives optimum 4⁻ᵐ for m copies. The tensor-product step is a written corollary.

## Local attainment

The first measurement has outcomes s=±1 with projectors Kₛ/4. In order 00,01,11 the symmetric matrix Kₛ has entries

    a = 2+s√2,   b = −s√2,   d = 2−s√2.

The k middle sites use X measurements. Put H equal to the product of their ±1 outcomes. On the last site accept with projector D Kₛ D/4 for D=diag(1,H). The local projector check projectors verifies scaled idempotence, trace and complementarity. Symmetry is built into the representation. All arithmetic is on integer pairs representing ℤ[√2].

Contraction of the middle sites leaves endpoint vectors (00 + H·11) and (00 + 10) in ket notation, each scaled by 2⁻⁽ᵏ⁺¹⁾ᐟ². The contraction follows because an X outcome has amplitude 1/√2 on zero and outcome sign divided by √2 on one. For each fixed (s,H), evaluate the three entries of the endpoint Gram matrix for Kₛ ⊗ D Kₛ D on the unscaled vectors. The result is (16,8,4), as certified by leafExact. Tracing over transcripts adds one term for each first outcome and doubles recursively at each middle site, flipping the sign on the negative branch. The recursion sums the first outcomes at its base. This changes summation order only. The first outcome is recorded before the final choice of projector.

Theorem feedback proves the sum has entries (4u,2u,u) with u initially 8 and doubling at each level. The common denominator 32·2ᵏ equals 4u. Theorem unitsPositive verifies positivity. Theorem optimum composes this computation with the lower bound. Its decoder assumptions express normalization at 4u and exact multiplication on the integral grid when the product remains on that grid. Reading (a,b) as (a+b√2)/(4u) meets these assumptions. The result compares false acceptance against every competing triple satisfying the two determinant inequalities and perfect target acceptance.

## Boundary and priority

Machine checking starts with the compressed determinant constraints and the stated endpoint matrix entries. Passage from complex Hilbert space to these constraints, dephasing, contraction of X measurements, interpretation of the pair arithmetic and decoder as real numbers, and physical realization are written arguments. The source-to-state translation is outside this proof. No claim concerns general noisy inputs or optimality under restricted hardware.

[Walgate et al.](https://arxiv.org/abs/quant-ph/0007098) already imply local attainability for a known pair by distinguishing the target from the orthogonal component of the alternative. [Virmani et al.](https://arxiv.org/abs/quant-ph/0102073) study local pure-state discrimination under other objectives. [Li, Han and Zhu](https://arxiv.org/abs/1909.08979) study GHZ verification against broader alternatives. The contribution sought here is an explicit checked construction for a specific preparation error. No priority claim is made for the optimal value.

Run Lean on formal/OneSided.lean from the repository root with the repository toolchain. The module imports Std. The concluding commands report theorem dependencies.
