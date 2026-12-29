# The exact adaptive game and its threshold

This supplement to the [two-reply theorem](THEORY.md) concerns all error levels. The first reduction also works if some complementary pairs have zero radius, for any finite query budget and any target depending only on the complementary entries and known diagonal. No physical aliasing, phase drift, confidence intervals or sampling model are assumed.

## Full reports reduce exactly to noisy equatorial parities

Use the notation of [Phase XI](../phase11/COMPLEX.md). The complementary entries z of an arbitrary density matrix with known populations belong to disks of radii Rₓ=√(pₓ p_{x̄}). Every vector in that product is realized by an X state, retaining only the diagonal and those entries.

Consider an abstract game. A deterministic policy chooses one equatorial azimuth per site per query. It receives any real number y satisfying

    |y − Bθ(z)| ≤ δ,    Bθ(z) = 2 Re Σₓ zₓ ∏ᵢ exp(i(1−2xᵢ)θᵢ),    δ = 2ε.

The adversary uses one common z for the entire transcript. For any deterministic policy the worst-case error is the supremum over z and compatible transcripts.

**Equivalence.** The attainable worst-case error bounds coincide exactly with those for arbitrary tilted product bases with full labelled reports subject to total variation ε, even under adaptive selection.

In one direction implement the abstract policy physically using equatorial measurements. Reported parity is within δ of its true value. For arbitrary states the full equatorial parity depends only on the complementary entries, by expanding the tensor product of local equatorial Pauli operators.

For the converse, run an arbitrary full-report policy internally. Whenever it requests a product basis, use the local azimuths of its transverse projections in the abstract game, choosing arbitrary azimuths for zero projections. Write g for the product of transverse lengths. Let d be the requested law for the diagonal state alone. An X state has the true law

    d_b + (−1)^weight(b) g Bθ(z)/2ⁿ.

Take the interval I of real s for which all d_b + (−1)^weight(b) s/2ⁿ are nonnegative. It contains 0 and the true scalar g Bθ(z). These vectors automatically sum to one. Project gy to the nearest point of I, then send the resulting law to the internal policy. Projection cannot increase distance to the true scalar, so the synthetic law lies within TV gδ/2 ≤ ε. The same X state works at every step. This argument makes no continuity assumption on the policy. Full tilted reports could carry more information on a restricted manifold of states. The proof uses the entire X-state family as a least favourable subclass.

## One threshold per radius profile

Denote the abstract minimax error for |z₀| by V(R,δ), allowing arbitrary finite nonnegative disk radii R. The known diagonal contribution to phase-optimized fidelity is added exactly. Abstract radii need not correspond to normalized states. For a common factor a>0, scaling the data and the estimate in each direction shows

    V(aR,aδ) = a V(R,δ).

The value is nondecreasing both in radii (inclusion of feasible states) and in error (inclusion of transcripts). For fixed R and 0<δ₁≤δ₂ this implies

    V(R,δ₁) ≤ V(R,δ₂) ≤ (δ₂/δ₁) V(R,δ₁).

Indeed V(R,δ)/δ = V(R/δ,1) decreases weakly as δ increases. Thus V is continuous on positive errors, and V ≤ cδ at K=n+1 yields continuity at zero. Put r=min Rₓ>0. The value at fixed r is smallest for the equal profile r·1. This profile occurs up to a common rescaling at uniform physical populations. Consequently the largest universal threshold in δ/r is determined **exactly by uniform populations**.

Combining [the small-error theorem](THEORY.md), the upper bound V(R,δ) ≤ min(cδ,R₀/2), continuity and monotonicity of V/δ, the equality set for the linear bound has the form

    {δ ≥ 0 : V(R,δ)=cδ} = [0, τ(R)],     0 < τ(R) ≤ R₀/(2c).

The sharp universal threshold ηₙ = τ(1) belongs to (0,1/(2c)]. If equality holds at the upper endpoint for R=1 then the fixed regular scan, with the option to return the constant midpoint, attains the adaptive optimum for every error at uniform populations. Indeed V is nondecreasing and already at its absolute ceiling there. This endpoint equality is open. At every profile V saturates no later than δ=R₀ by comparing the zero target coherence with a target coherence of radius R₀ and issuing midpoint reports.

## A finite algebraic decision method

At fixed n and budget K, write each azimuth as a pair (u,v) with u²+v²=1 and expand Bθ using u+i(1−2xᵢ)v. For each query j denote the resulting n pairs by Aⱼ. Define Compatible(z) by the disk inequalities and |yⱼ−B_{Aⱼ}(z)|≤δ for every j. A policy guaranteeing error at most a≥0 exists precisely when the following first-order real sentence holds with the displayed parameters:

    ∃A₁ on the circles, ∀y₁, …, ∃A_K on the circles, ∀y_K,
    ∀z,z′,s,s′,
        [Compatible(z) and Compatible(z′)
         and s,s′≥0 and s²=|z₀|² and s′²=|z′₀|²]
        implies |s−s′|≤2a.

Each existential move depends only on earlier reports. Empty transcripts impose no terminal restriction. For feasible transcripts the compatible disk intersection is compact, and the midpoint of the extreme moduli achieves half the diameter. This proves both directions, including arbitrary deterministic choices. The terminal universal variables preserve a common physical state throughout each path.

To detect **strict improvement**, existentially quantify a with 0≤a<cδ outside the sentence. This is equivalent to V<cδ even if the infimum over policies is unattained. Set R=1 for the universal threshold. At fixed K the constant c is algebraic, specified for instance by the smallest positive zero of the Chebyshev polynomial T_K if K is even, or via c=1/[K √((1−cos(π/K))/2)] with cos(π/K) the largest real zero of T_K+1 for any K. In the first representation the zero is sin(π/(2K)) and c is the reciprocal of K times that zero.

Apply effective real quantifier elimination to obtain a Boolean combination of univariate polynomial inequalities in δ. Isolate real roots, partition the line into points and intervals, and take the left boundary of strict improvement on δ>0. The preceding interval theorem identifies that boundary with ηₙ. Thus **ηₙ is an effectively computable positive real algebraic number**. The same holds for τ(R) at algebraic positive radii. See [Basu, Theorem 2.1 and §2.1.1](https://www.math.purdue.edu/~sbasu/raag_survey2011.pdf#page=4) for effectiveness of elimination. No numerical threshold has been computed by this method. The terminal disk dimension alone grows exponentially and the alternating quantifiers are an additional computational obstacle.
