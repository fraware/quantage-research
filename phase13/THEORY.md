# Two replies at the penultimate query

27 December 2026. Written proof for the model of [Phase XII](../phase12/ADAPTIVE.md). This is a proposed mathematical result, pending independent reconstruction. No formal certification or priority claim.

## Statement

Fix n ≥ 2. Supply exact computational populations p on n qubits. Take one representative x per complementary pair of binary words, with the target pair indexed by the zero word after local relabelling. Set r = minₓ √(pₓ p_{x̄}) > 0. The parameter is the maximum squared overlap with a balanced superposition of the two target words over its relative phase. Its unknown part is |ρ[0,1…1]|.

A deterministic policy obtains K = n+1 further local binary product projective measurements on identical copies. It chooses each setting from all previous reports, and receives the full labelled distribution with arbitrary total variation error ≤ ε per setting. It then returns any real estimate. Set δ = 2ε and c = 1/[K sin(π/(2K))]. Let E be the infimum of worst-case absolute error over policies.

**Theorem.** For every n ≥ 2 there exists ηₙ > 0 such that

    E = cδ   whenever   0 < δ/r < ηₙ.

The threshold is uniform over populations at fixed n. The [fixed regular scan](../phase11/COMPLEX.md) proves the upper bound. [Phase XII](../phase12/ADAPTIVE.md) supplies the lower bound for odd n. Here we prove it for **even n**, including n = 2. The threshold is existential. The theorem does not address expected risk under policy randomization, multinomial sampling, intermediate noise or vanishing nuisance populations.

### Strategy

When K is odd the hardest vertex of the limiting regular signed-sum polygon might point along the last generator. A nonzero penultimate reply obstructs centering the two states on that particular line. Compare two paths of the same policy. The zero reply probes precisely the missing direction. Its last query might be completely different, which necessitates a separate global and local minimization over that query. The two paths bound all K first variations of the regular polygon. A discrete Fourier argument shows that these variations cannot simultaneously vanish for a nontrivial perturbation.

## 1. Shared prefix and two legal transcripts

Suppose along a sequence δ/r → 0 policies have worst-case errors strictly below cδ. If the theorem fails such a sequence exists by the definition of infimum. Suppress sequence indices. Fewer queries are padded. Restrict to states with diagonal p and only complementary coherences zₓ, with conjugate entries understood. The matrices are positive if |zₓ| ≤ r, by their two-by-two blocks. For any product basis j the distribution change from adding d to z is

    2⁻ⁿ (−1)^weight(output) Bⱼ(d),

where Bⱼ is the real full parity response. In particular |Bⱼ(d)| ≤ δ is equivalent to TV change ≤ ε. This holds for tilted axes since every lower-support term vanishes on a complementary perturbation.

Answer the first n−1 queries with the diagonal state. After query n is chosen, use the [Phase XII lift](../phase12/ADAPTIVE.md) L(u) of a complex target entry u. Assign each of the first n−1 queries a different site and put a unit equatorial axis perpendicular to the corresponding projected axis there. Complete their tensor product with a linear combination of X,Y at the remaining site. Its target entry is freely chosen, every complementary entry has modulus |u|, and the first n−1 responses vanish. Let ℓ be the kernel line of BₙL, arbitrary if the functional vanishes, and v a perpendicular unit vector.

* Path B uses the law of L(δv) at query n. Every center L(u) with v·u=δ produces the prefix reports.
* Path A uses the diagonal law at query n. Its first n settings coincide with those of B. Every center with zero response to the first n settings produces its prefix reports.

Here and below the common diagonal is implicit. On either path the policy has fixed its final setting before the center is selected. Report the chosen center's law for that final setting. A pair centered there with complementary perturbations ±δD is indistinguishable along that path when |Bⱼ(D)| ≤ 1 and both states are positive. Separate paths need not share the underlying pair.

## 2. Near equality on B

Recall the product duals from [Phase XI, §4](../phase11/COMPLEX.md). Denote the local azimuth at site i in setting j by θᵢⱼ modulo π, and the product of transverse lengths by gⱼ. For each j independently assign the other n settings bijectively to the n sites by σⱼ. Put P(θ) = cos θ X + sin θ Y and

    Aⱼ = gⱼ ∏ᵢ sin(θᵢⱼ−θᵢ,σⱼ(i)),
    Dⱼ = [⊗ᵢ P(θᵢ,σⱼ(i)+π/2)] / (2ⁿ Aⱼ),
    λⱼ = Dⱼ[0,1…1].

Here Dⱼ is identified with its complementary entries. The parity responses are the jth coordinate vector, and every entry has modulus |λⱼ|. Changing representatives modulo π only changes signs of generators. The generator line angle is

    −Σᵢ θᵢ,σⱼ(i) − nπ/2    modulo π.

Let R be the maximum modulus of Σ sⱼλⱼ over all independent assignments and signs ±1 on B. As shown in Phase XII, the product construction gives a scaled witness of target magnitude δ min(R,1) and other magnitudes ≤ δ/c. A singular menu (a zero transverse factor or a repeated local azimuth at any site) gives target magnitude δ via a perpendicular product. The line-centering argument there achieves at least the target magnitude times √[(1−t²)/(1+t²)], where t = δ/(r−δ/c). Thus singular B menus disappear and R → c since R ≥ c.

We record the equality implications carefully. For each assignment the signed radius is at least c Σ|λⱼ| by the planar zonotope perimeter inequality. All denominators stay separated from zero. Pass to a limiting menu. Choosing assignments minimizing each |Aⱼ| gives ∏ |λⱼ| ≥ K⁻ᴷ by averaging their log products over permutations and applying the Vandermonde determinant bound at each site. Thus c ≥ c Σ|λⱼ| ≥ c with equality throughout. Equality forces gⱼ=1, each site's points exp(2iθᵢⱼ) regular, and the minimum log product equal to its permutation average at each j. All assignments hence give the same |λⱼ|=1/K and regular signed-sum polygons. Changing a single assignment leaves K−1 equally spaced generator lines in place, fixing the last line too. Swapping the two settings k,l in that assignment at sites i,i′ gives

    θᵢₖ − θᵢₗ = θᵢ′ₖ − θᵢ′ₗ    modulo π.

For any k,l there exists j distinct from them. Hence, after subtracting common site offsets, the limiting angles agree across sites. Offsets rotate all target directions together and preserve all projection and modulus arguments.

Label the final query 0 and order the shared prefix by limiting azimuth jh, 1 ≤ j ≤ K−1, h = π/K, with the final B angle tending to 0. This labelling is solely for the proof, with chronological prefix and assignments unchanged. Subtract small additional site offsets to make the angles of label 1 exactly h. Write

    θᵢⱼ = jh + eᵢⱼ,      qⱼ = −log gⱼ ≥ 0,       eᵢ₁ = 0

using nearby real representatives. Put ρ = max(|eᵢⱼ|,qⱼ) on B. If ρ=0, any regular vertex away from the last generator gives the exact contradiction on B by collinear centering as detailed below. Thus pass to ρ>0 and let e/ρ → U, q/ρ → Q by compactness, with combined maximum norm one.

In the regular limit the generator lines are jh in a common frame with line 0 horizontal. For odd K the K peak directions modulo π are precisely the generator lines. Write wₗ for their unit vectors. Each support

    Hₗ = Σⱼ |wₗ · λⱼ|

is smooth near the regular limit since no cosine vanishes. It equals c there. The maximizing signs at the limit give vector c wₗ by reflection symmetry. For every fixed choice of assignments and every l ≠ 0 on B we must have Hₗ < c eventually. Indeed, take the signed sum D attaining that support. Its target tends to c wₗ, which has nonzero normal projection on v in the limit because ℓ tends to line 0. Reverse D if necessary and let w be its unit target direction with v·w positive. Choose u = δw/(v·w). Its magnitude is at least δ and is O(δ) for fixed n. The perturbation δD has target magnitude below δ eventually and all entries O(δ). Positivity follows and the half-gap in modulus is exactly δ times the signed target length, at least δHₗ. This contradicts strict improvement if Hₗ ≥ c. Consequently

    dHₗ[U,Q] ≤ 0   for every assignment and l ≠ 0.          (1)

## 3. The missing direction on A

On A the last azimuth at site i is aᵢ modulo π and its transverse product is g. They need no a priori proximity to the last B query. First, every assignment for D₀ must have 2ⁿ |A₀| > 1/c. Otherwise take its perpendicular numerator scaled to target size cδ as the perturbation, and the same scaled numerator as the center. All prefix responses vanish and the final perturbation response is at most δ. The pair is positive for small δ/r and the half-gap is cδ. In particular g stays positive and each aᵢ stays separated from every prefix angle at its site, since any such pairing occurs in some assignment. All duals are uniformly bounded on A. Pass to limits for these last-query parameters.

Choose any assignment for D₀ and orient the center along its target line, of magnitude r/2, by scaling its numerator. This center annihilates the prefix. For any assignments of the other generators let H be their total absolute projection including λ₀ onto this line. Choose signs giving positive projection H, and call the perpendicular component of the signed sum J. For small δ/r the states are positive by boundedness. The half-gap divided by δ is at least

    H − C (δ/r)² J²,                                       (2)

with C bounded along the sequence. Indeed, for a=r/2 the exact value is 2aH divided by the sum of √[(a±δH)²+δ²J²]. Bound each root above by a±δH + δ²J²/[2(a±δH)], using δH < a/2. Thus every limiting H is ≤ c.

### Global uniqueness at the regular prefix

At the limiting prefix all the possible λ₀ lines coincide. The maximum over assignments of |λ₀| is at least

    (1/g) [∏ᵢ |sin aᵢ / sin(K aᵢ)|]^(1/n),

by the geometric mean over permutations and the sine product formula, with value 1/K in each factor at zero. For j ≠ 0, assigning the final setting to site i in Dⱼ gives projected magnitude

    (sin(jh)/K) |cot(jh−aᵢ)|.

Indeed the regular length 1/K is multiplied by sin(jh)/|sin(jh−aᵢ)| and the new line angle is jh−aᵢ. Choose i minimizing the factor |sin aᵢ/sin(K aᵢ)|, and use that same site for the final setting in every j ≠ 0 assignment. Assignments for distinct generators are independent. The resulting maximum H times K is at least

    F(aᵢ) = K |sin aᵢ/sin(K aᵢ)| + Σ_{j=1}^{K−1} sin(jh) |cot(jh−aᵢ)|.

We show F(a) ≥ Kc, with equality only at zero modulo π. By symmetry take 0 ≤ a ≤ π/2 and m = floor(a/h). Nonzero grid points have already been excluded. For m < j ≤ (K−1)/2 the pair j,K−j contributes at least

    sin(jh) sin(2jh) / [sin²(jh)−sin²(a)] ≥ 2 cos(jh),

using the absolute sum bound and the cotangent addition identity. For m=0 this proves the claim with K |sin a/sin Ka| ≥ 1 and strictness for a>0. For m≥1 discard the other pairs. The first term exceeds the missing regular contribution since

    K sin(mh) > 1 + 2 Σ_{j=1}^m cos(jh)
              = sin(mh) cot(h/2) + cos(mh).

Indeed the ratio of the right side to sin(mh) decreases in m and at m=1 equals (1+2cos h)/sin h < K. To check the last inequality, h ≤ π/3 and 1+2cos h ≤ 3−h²+h⁴/12 < 3(1−h²/6) ≤ 3 sin h/h. This proves strictness. Since H ≤ c at the limit, the minimizing factor is 1/K. If any other factor is larger, the geometric mean improves strictly using the same projected contributions. Thus every aᵢ tends to zero modulo π, and g tends to one.

### First variation on A

Let H̄ be H averaged over independent uniform assignments, the line for each projection always set by that same choice of λ₀. Write P for the shared prefix variables, b=(aᵢ) for the final A angles near zero and q=−log g. This function is smooth near zero. At P=0 the average of the λ₀ lengths is at least

    (exp q)/K · [∏ᵢ |K sin aᵢ / sin(K aᵢ)|]^(1/n).

For each i, the logarithm of the factor is (K²−1)aᵢ²/6 + O(aᵢ⁴). The other averaged absolute projections sum to at least their regular value by the m=0 pair bound separately for each site. Consequently for some κ>0,

    H̄(0,b,q) ≥ c + κ (‖b‖² + q)

locally. Smoothness and the inequality 2xy ≤ x²+y² with rescaling give

    H̄(P,b,q) ≥ c + d_P H̄(0)[P] + (κ/2)(‖b‖²+q) − O(ρ²).

The mixed error before absorption is O(ρ(‖b‖+q)+ρ²). Also each J in (2) is O(ρ+‖b‖+q), since the regular signed vertex is parallel to the projection line. Its squared penalty is absorbed by the same positive term and O(ρ²) as δ/r → 0. Strict improvement on A forces d_P H̄(0)[P] ≤ O(ρ²).

The derivative of the moving projection line contributes zero at regularity since the signed sum there is parallel to it. Varying b alone has zero derivative by the interior minimum. Varying q alone has derivative 1/K. The derivative of the fixed-direction average H₀ on B consequently satisfies

    average dH₀[U,Q] ≤ Q₀/K.                              (3)

Here Q₀ refers to the last **B** query. The omitted tilt term matters because the last queries on the two paths need not coincide.

## 4. Infinitesimal rigidity

Sum the averaged derivatives over all K directions. The first variation in each generator's direction cancels by symmetry of the regular peak directions about that generator. The length contribution is Kc times the sum of the averaged length derivatives. From the product formula,

    average d log |λⱼ| = Qⱼ − (1/n) Σᵢ Σ_{k≠j} cot((j−k)h) (Uᵢⱼ−Uᵢₖ).

Summing in j kills the cotangent term by the zero row and column sums. The regular lengths are 1/K. Thus (1) and (3) imply

    c Σⱼ Qⱼ = Σₗ average dHₗ ≤ Q₀/K.

Since c>1/K and Qⱼ≥0, every Qⱼ vanishes. All averaged derivatives are zero. For l ≠ 0, every assignment has derivative zero individually by (1).

Orient each generator near its regular vector by a fixed sign per assignment. Change the assignment of a single generator j. Subtracting the two support derivatives for each l ≠ 0 shows that its vector derivative has the same projections for either assignment onto all these lines, since the nonzero projection signs agree at the limit. Two such lines are independent, even when K=3. Hence the vector derivatives coincide. In particular the angular derivatives −Σᵢ Uᵢ,σⱼ(i) are independent of assignment. The same transposition argument as before gives Uᵢⱼ = αᵢ + uⱼ. Our gauge Uᵢ₁ = 0 leaves only a common row, denoted uⱼ with u₁ = 0.

For this row the log length variation is Σ_{k≠j} cot((j−k)h) uₖ and the angular variation is uⱼ up to a common rotation. Consequently all K zero support derivatives give a circulant system. With p* = (K−1)/2, indices modulo K and −p* ≤ a ≤ p*,

    0 = K dHₗ = Σₐ [ cos(ah) Σ_{k≠l+a} cot((l+a−k)h) uₖ − sin(ah) u_{l+a} ].

On the complex mode uⱼ = exp(2imjh), 1 ≤ m ≤ p*, the inner cotangent sum acts by −i(K−2m). Indeed its real part cancels by pairing. The sine sum Σ_{d=1}^{K−1} cot(dh) sin(2mdh) equals K−2 at m=1 and decreases by two at each subsequent step up to p*, by subtracting successive sines and summing cosines. Set A = csc((2m+1)h/2), B = csc((2m−1)h/2). Summing the centered geometric series gives

    Σₐ cos(ah) exp(2imah) = (−1)ᵐ (A−B)/2,
    Σₐ sin(ah) exp(2imah) = (−1)ᵐ (A+B)/(2i).

The eigenvalue of K dH is

    i (−1)ᵐ [(K−2m)(B−A) + A+B]/2,

which is nonzero since B>A>0. The remaining nonconstant modes are conjugates. Only constant u survives, hence u=0 in our gauge. This contradicts the combined maximum norm one of U,Q. The contradiction proves the theorem.

## Interpretation, provenance and checks

The proof never compares a law on one path with the state pair for the other path. It compares parameters of two menus forced to share their first n settings. The unmeasured complex center on each path must be chosen before issuing that path's final reply. Uniformity as δ/r tends to zero uses compactness only for finite menus, assignment choices and tangent vectors, with no regularity of the policy.

The polygon radius inequality and equality characterization follow from [Ambrus and Grundbacher, Proposition 10 and the proof of Proposition 1](https://arxiv.org/pdf/2502.13752#page=21). [Foucart, §1 and inaccurate observations](https://foucart.github.io/publi/OR_NonlinearQ_v3.pdf) provides context on worst-case recovery of nonlinear quantities. [Phase XI](../phase11/COMPLEX.md) details prior GHZ designs and rank comparisons. Those ingredients and elementary Fourier diagonalization are established methods. The proposed extension is the two-reply argument with a global last-query bound and infinitesimal rigidity. Historical priority remains undetermined.

The [diagnostic](theory.py) checks the global scalar bound, Fourier multipliers, linearized rank and the assignment-averaged support derivatives on small examples. It includes a direct check of projection lengths and both sign conventions through absolute values. Run `OPENBLAS_NUM_THREADS=1 python -m phase13.theory` from the repository root. [Saved output](theory.json) contains deterministic counts. Floating-point diagnostics do not prove the inequalities or the existential threshold.
