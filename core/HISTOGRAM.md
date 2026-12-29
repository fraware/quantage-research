# What a complete Z histogram and one parity identify

Consider an arbitrary fixed state of N ≥ 2 qubits. Retain the full computational-basis population histogram q and the signed expectation X of the product of all Pauli X measurements. The target F is the larger of the probabilities for the two projectors onto (|0…0⟩ ± |1…1⟩)/√2. Optimizing over a continuous relative phase is a different target.

## Sharp identification and impossibility

Pair each word i with its bitwise complement j exactly once. Set the pair capacity to 2√(qᵢ qⱼ). Write P for q₀…₀ + q₁…₁, A for the constant pair's capacity, B for the sum of all other capacities, and R = |X|. Assume q is a probability distribution.

The measurements are jointly possible exactly when R ≤ A+B. In that case the full range of compatible fidelities is

    (P + max(0,R−B))/2 ≤ F ≤ (P + min(A,R+B))/2.

**Necessity.** The product Pauli operator interchanges the members of each pair. The pair's signed contribution is 2 Re ρᵢⱼ. Positivity on that pair bounds its magnitude by its capacity. Contributions sum to X. Twice the target equals P plus the magnitude of the constant pair's contribution. Applying both triangle inequalities gives the displayed bounds.

**Construction.** For any F inside the interval choose the constant contribution y with magnitude 2F−P and sign matching X, using the positive sign at zero. The residual X−y has magnitude at most B. For each remaining pair take the residual clipped to its allowed interval and subtract that contribution from the residual. Each step leaves a residual of magnitude at most the sum of the remaining capacities. For each pair use diagonal entries qᵢ, qⱼ and real off-diagonal entries equal to half its assigned contribution. All two-by-two blocks are positive since their determinants are nonnegative. Their direct sum has trace one, reproduces every Z population and X parity and realizes F. In particular the two ends of a nondegenerate interval supply explicit indistinguishable states for this information model.

**Exact recovery.** Under feasibility, F is uniquely identified precisely if A = 0, B = 0 or R = A+B. Each equality forces agreement of the two bounds. Otherwise A and B are positive and R < A+B. Both upper candidates A and R+B then strictly exceed both lower candidates 0 and R−B. This rules out point identification even for infinitely many ideal measurements of those summaries.

**Example.** Set q₀₀₀ = q₁₁₁ = 2/5 and X = 3/10. Put the remaining mass on 001 alone. Then B = 0 and F = 11/20. Splitting the remainder equally across 001 and 110 gives B = 1/5 and the interval [9/20,13/20]. [Population replay](../phase17/histogram.py) checks this example with rational outward rounding.

## Formal boundary

[Histogram.lean](../formal/Histogram.lean) works in integer units. For a common positive denominator m use p = mP, x = mX, a = mA and bs the list of remaining capacities each multiplied by m. Write f = 2mF. Theorem `construct` certifies the executable allocator on a list of any length including zero. Theorem `compatible` applied to a :: bs characterizes feasibility of the signed sum. Theorems `necessary`, `sufficient` and `sharp` give the interval equivalence for every integer f with explicit witness. Theorem `endpoints` proves both extrema feasible. Theorem `singleton` characterizes point identification. Kernel checking uses Std, with axiom dependencies printed by the module. Run `lean formal/Histogram.lean` in the repository's pinned Lean environment.

The block interpretation, ordered complementary pairing, nonnegative normalized histogram, exact square roots and extension to arbitrary reals are mathematical arguments outside the integer reduction. Rational populations need not yield rational capacities. For irrational capacities, certified upper bounds enlarge the interval conservatively. Certified lower capacities suffice for constructive inner witnesses when feasible. Rounded upper capacities do not establish physical attainability. With finite shots, a zero cell count does not establish zero probability. The guarantees for two compressed summaries in [Phase XVII](../phase17/SHARP.md) do not transfer to exact recovery from sampled histograms. Use simultaneous confidence sets for all used cells, parity and calibration uncertainty before making any population claim. Full X counts might add further restrictions.

## Independent finite enumeration

Run `python -m core.interval | diff core/interval.json -` at the repository root. The [standard-library replay](interval.py) enumerated 1,364 capacity vectors and 1,118,480 signed allocations, checking all 47,650 compatible pairs of signed sum and absolute endpoint contribution. It also checked the exact recovery criterion against each empirical support set. The common population offset p is omitted. This tests the combinatorial reduction only. The grid includes lists that need not have an associated physical histogram.

A second replay checks physical realizations on two sites. Take all 255 nonzero vectors of four roots in {0,1,2,3}, count proportional vectors separately, and normalize their squared entries by their sum m. For every feasible integer parity numerator x and magnitude numerator c, construct the physical block matrix at scale 2m. The integer tests check both determinants, trace, parity from the anti-diagonal, and the two cat projectors through explicit quadratic forms. This covers 20,415 constructions with multiplicity.
