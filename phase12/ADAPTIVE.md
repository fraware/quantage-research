# Adaptive product measurements at positive error

Written argument, 27 December 2026. This extends [Phase XI, §§2–4](../phase11/COMPLEX.md). The target is the maximum over phase of squared GHZ overlap. The unknown part is the modulus of one complementary coherence. A central adversarial transcript alone loses a factor because opposite coherences have equal modulus. We reserve the penultimate reply to place the center of the eventual pair on a line.

## Result

Let n ≥ 2, K = n+1, c = 1/[K sin(π/(2K))]. Supply the exact computational populations p and allow K **additional** binary product projective settings on identical copies. Each setting reports a full labelled law within total variation ε of the truth. A deterministic policy chooses each setting from all earlier reports and returns an arbitrary real estimate. Fewer queries are padded. Let E denote the infimum of worst-case absolute error over policies. Relabel the target as the zero word. Put rₓ = √(pₓ p_{x̄}), r = minₓ rₓ and δ = 2ε.

For r > 0, 0 < δ < r/(1+1/c), put M = r−δ/c and t = δ/M. Then

    cδ √[(1−t²)/(1+t²)] ≤ E ≤ cδ.

In particular E = 2cε + O(ε³/r²) at small error. For each **odd n ≥ 3**, there exists ηₙ > 0 such that **E = 2cε exactly** whenever 0 < δ/r < ηₙ. The threshold is existential. The policy need not be continuous and is free to depend on p and ε.

At any populations and error, min(r₀/2, ε) ≤ E ≤ min(r₀/2, cδ). Indeed, use two states with all coherences zero except the target at 0 and min(r₀,2ε), and always report the law of their midpoint. Each true law is within ε by trace distance. The upper bounds use the fixed regular scan or constant midpoint. In particular saturation is proved at ε ≥ r₀/2.

## The adversarial transcript

Use X states, retaining only the diagonal and complementary pairs. An off-diagonal array z is feasible precisely for |zₓ| ≤ rₓ, with conjugate entries understood. For any setting j the probability difference induced by a change d in z equals

    (−1)^weight(output) 2⁻ⁿ Bⱼ(d),

where Bⱼ is the full parity response. Every lower-support term vanishes on an antidiagonal perturbation. Thus TV from a reported center is |Bⱼ(d)|/2, even for tilted axes. The center is a physical state.

Reply with the diagonal state's law on the first n−1 queries. Assign those queries in order to distinct sites 1 through n−1. On each assigned site take a unit equatorial axis perpendicular to the corresponding projected measurement axis, arbitrary if the projection is zero. On the last site take a freely varying real combination of X and Y. The tensor product of these n factors is Hermitian and purely antidiagonal. Its target entry is an arbitrary complex number u, since the first n−1 factors each contribute a fixed unit complex number. Write L(u) for its complementary entries. This real-linear lift has

    L(u)₀ = u,      |L(u)ₓ| = |u|,      Bⱼ L(u) = 0 for j < n.

After the policy chooses query n, the real linear functional BₙL on the plane has a kernel line ℓ. If zero, take any line. Fix a unit normal v to ℓ. Reply with the law induced by L(δv). This is feasible since δ < r. Every center L(u) with v·u = δ and |u| ≤ M has produced exactly the same reports up to this point. In particular, query K is now fixed. For that query report the law of whichever such center we ultimately select.

## Selecting the final pair

We recall the product construction in [Phase XI, §4](../phase11/COMPLEX.md). For the realized menu, it yields a complementary array d with

    b = |d₀| ∈ [cδ,δ],     maxₓ |dₓ| ≤ δ/c,     |Bⱼ d| ≤ δ.

Here are the details needed for the equality argument. If a setting has a zero transverse factor or two settings share an azimuth modulo π at any site, a single perpendicular product annihilates all K settings. Assign a shared pair to that site or discard the zero setting, then assign the rest injectively. Scale this product to b = δ.

Otherwise for each j independently assign the other n settings bijectively to the n sites by σⱼ. With θᵢⱼ the azimuth, gⱼ the product of transverse lengths and P(θ) = cos θ X + sin θ Y, take

    Aⱼ = gⱼ ∏ᵢ sin(θᵢⱼ−θᵢ,σⱼ(i)),
    Dⱼ = [⊗ᵢ P(θᵢ,σⱼ(i)+π/2)] / (2ⁿ Aⱼ).

The parity responses of Dⱼ are the jth coordinate vector, and all its complementary entries have the same modulus as its target λⱼ. Choose assignments maximizing R = max_{sⱼ=±1} |Σ sⱼλⱼ|, then maximizing signs. The signed polygon inequality gives R ≥ c Σ|λⱼ| for every assignment. For the special choice minimizing each |Aⱼ|, averaging log products over permutations and applying the unit-circle Vandermonde bound site by site gives

    Σ log |Aⱼ| ≤ Σ log gⱼ + (1/n) Σᵢ Σⱼ Σₖ≠ⱼ log |sin(θᵢⱼ−θᵢₖ)|
                ≤ K log K − Kn log 2.

Thus ∏|λⱼ| ≥ K⁻ᴷ for that choice and R ≥ c for the maximizing choice. Take b = δ min(R,1) and d the complementary entries of (b/R) Σ sⱼDⱼ. The three bounds follow.

Choose the sign of d such that w = d₀/b has v·w ≥ 0. If v·w ≥ t, choose u = δw/(v·w). Then b ≤ |u| ≤ M, and the states with complementary entries L(u) ± d differ in target modulus by 2b. Otherwise choose u of length M on the line v·u = δ with its projection along ℓ on the same side as w. Their directions differ by at most arcsin t. In this case,

    (|u+d₀| − |u−d₀|)/2
      = 2 u·d₀ / (|u+d₀| + |u−d₀|)
      ≥ b √(1−t²) / √(1+(b/M)²).

The denominator estimate uses the quadratic mean. In both cases the entries satisfy the disk constraints by M + δ/c = r. Each state admits every recorded law within ε. Since the policy is deterministic they follow the same path. Half the modulus gap bounds its worst-case error from below. This proves the claimed finite-error inequalities.

## Exactness for odd site counts

Suppose for fixed odd n there were policies with error strictly below cδ along a sequence δ/r → 0. The preceding argument forces b/δ → c. The exceptional menus disappear since c < 1. Thus the maximum R over assignments tends to c.

For **every** assignment, |λⱼ| ≤ R/c, so the denominators |Aⱼ| stay bounded away from zero. By compactness pass to a limiting menu, retaining the maximizing assignments and signs along a subsequence. All assignments and signed sums are continuous there. In the limit choose assignments minimizing each |Aⱼ|. The chain

    c ≥ R_min ≥ c Σ |λⱼ| ≥ c K (∏ |λⱼ|)^(1/K) ≥ c

is equality, where R_min denotes the signed radius for these minimizing assignments. The log-product bound must be tight, including the comparison of the minimum with the average over each finite permutation set. Thus every assignment gives the same |Aⱼ| at each j, all |λⱼ| = 1/K, and every assignment has signed radius c. Equality in the polygon bound forces a regular 2K-gon. In particular the K generator lines are distinct and equally spaced. Changing only σ_K keeps K−1 lines fixed. Their regular completion is unique, hence the line of λ_K is independent of σ_K in the limit.

Choose σ_K assigning the first n queries to sites in order. The numerator of D_K uses the first n−1 factors of the lift up to signs and a last factor killing query n. Its target direction thus spans ℓ at each nonexceptional menu, since BₙL is then nonzero. Consequently in the limit ℓ is the line of the last generator for the maximizing assignment as well.

For even K no vertex of a regular 2K-gon centered at zero is parallel to an edge. Indeed the angles of the vertices are α+jπ/K and those of edge directions α+(j+1/2)π/K+π/2. Their minimum separation modulo π is π/(2K). A signed sum of maximal length is a vertex by strict convexity of the disk. Hence in the limit |v·w| ≥ sin(π/(2K)) > 0. Eventually the collinear case applies, giving error at least b ≥ cδ, a contradiction. This compactness argument concerns only realized menus, independent of how policies branch elsewhere.

For even n the limiting polygon has vertices parallel to the last generator. The argument then proves the sharp leading coefficient with a cubic remainder. Exact finite-error optimality in that case, the intermediate error range, populations with zero nuisance radii, randomized policies evaluated in expectation and finite-shot confidence bounds are outside this result.

## Scope and prior work

The proof concerns deterministic uncertainty on each full outcome distribution. Neither phase noise in an apparatus nor sampling noise is inferred from this assumption. [Foucart, §1 and the discussion of inaccurate observations](https://foucart.github.io/publi/OR_NonlinearQ_v3.pdf) treats nonlinear recovery with linear observations and convex uncertainty. The regular polygon inequality and its equality statement appear in [Ambrus and Grundbacher, Proposition 10 and proof of Proposition 1](https://arxiv.org/pdf/2502.13752#page=21). Phase XI used both lines of work for fixed designs. The additional step here is to reserve one real coordinate of a physical center until the policy has committed to its last setting. This is a written proof. Historical priority and machine verification are unestablished.

## Implementation check

Run `OPENBLAS_NUM_THREADS=1 python -m phase12.adaptive_check` from the repository root. The [checker](adaptive_check.py) exhausts assignments and signs for 48 small regular, perturbed and tilted menus at two error levels each. It diagonalizes every local observable, forms the full outcome laws, checks the earliest reports before selecting the final pair, and tests density positivity, populations, TV and the modulus gap to numerical tolerance. [96 tests](adaptive_check.json) exercise both geometric branches. These are prescribed menus representing possible paths. No random policy sample or exact arithmetic claim is involved.
