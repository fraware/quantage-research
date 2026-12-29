# Quantitative reconstruction of the adaptive lower bound

28 December 2026. Internal mathematical audit after reading [the proposed argument](../phase13/THEORY.md). No logical obstruction found within its stated model. The delicate points are controlling a completely different last query on the all-zero path, and controlling *all* assignments from one-sided bounds. Below is a quantitative reconstruction with an explicit sufficient interval, including even registers. This is a written argument pending external review. It does not evaluate the sharp transition.

## Result and assumptions

Take n ≥ 2, K=n+1, h=π/K, c=1/(K sin(h/2)), δ=2ε. Computational populations are known exactly and r is the minimum over complementary pairs of √(pₓ p_{x̄}), strictly positive. Estimate the maximum squared overlap over relative phases of a balanced cat on a specified complementary pair. Each of K further binary local product projective settings on identical copies supplies an arbitrary full labelled distribution within total variation ε of the truth. A deterministic policy chooses each setting from prior reports. Let E denote minimax absolute error. Then

    0 < t = δ/r ≤ K⁻⁴⁰   for even n    implies    E = cδ.
    0 < t = δ/r ≤ K⁻¹²   for odd n     implies    E = cδ.

This suffices at every fixed size and is polynomial in K for the dimensionless ratio. The absolute scale still includes r ≤ 2⁻ⁿ. This very small interval has no operational precision claim. This yields an effective lower bound on the positive threshold for even n and replaces the exponential size dependence of [the earlier odd-register bound](../phase13/ODD.md) by polynomial dependence. All estimates below take K≥3. In particular 1/2<c≤2/3 (monotonicity of x/sin x).

Use the [scalar game reduction](../phase13/GAME.md). To check the critical direction, in the lower-bound family keep only diagonal and complementary entries z. Every choice in disks of radius r is physical by block positivity. For tilted queries the true law is the diagonal law plus a parity sign times gB/2ⁿ, g the product of transverse lengths and B the equatorial parity at the requested azimuths. Simulate such a report by multiplying a δ-accurate scalar response by g and clipping to the interval making that law positive. This costs TV ≤ δ/2 because the true scalar is in that interval. One common state works along the path. Thus for the lower bound it suffices to defeat arbitrary deterministic scalar strategies with **equatorial** queries. This removes all tilt terms from the rigidity problem. The [fixed regular scan](../phase11/COMPLEX.md) supplies the upper bound. Bit flips relabel the target as the zero word. The unknown term is |z₀|.

## 1. Construct two paths

Assume a policy guarantees error strictly below cδ. Reply zero to the first n−1 parities. After setting n, the real-linear lift L(u) is a product of n−1 unit equatorial axes killing the first n−1 queries at distinct sites, times an X,Y combination on the unused site chosen for target entry u. Each complementary entry has magnitude |u|. Let v be a unit normal to the kernel line of the parity at setting n on this lift, arbitrary when the functional is zero. Consider two possible replies to that same setting.

* B uses the response at L(δv). All centers L(u) with v·u=δ have identical first n replies.
* A uses zero. Any center annihilating the first n queries is available.

The last settings are now fixed separately. Reply at the chosen center. Opposite perturbations with each parity change at most δ create two compatible states if the disks allow both. A half-gap in target modulus ≥ cδ on either path contradicts the guarantee.

Label the last query 0. For every j assign the other n settings bijectively to the sites using σ. Form the tensor of equatorial axes at θᵢ,σ(i)+π/2 divided by

    ∏ᵢ 2 sin(θᵢⱼ−θᵢ,σ(i)).

Its parity responses are the jth coordinate vector by Pauli orthogonality. Denote the tensor by Dⱼ and its complex target entry by λⱼ. All complementary entries have length |λⱼ|. The line angle is −Σᵢθᵢ,σ(i)−nπ/2 modulo π. Assignments are independent for distinct j. Let R be the largest signed-sum norm of the λⱼ across all assignments on B.

For any K generators of total length S the signed radius is at least cS, by the perimeter 4S of their zonotope with ≤2K sides. This includes collinear configurations by continuity. If a local azimuth is repeated on B, annihilate both settings at that site and the rest at distinct sites. This produces an invisible product of unit target magnitude. Otherwise take a maximizing signed sum of the Dⱼ scaled by δ/max(1,R). The perturbation target magnitude is b=δ min(1,R), with all entries bounded by δ/c. In the repeated case use δ times the invisible product, b=δ. Orient the target unit direction w to satisfy v·w≥0.

Write M=r−δ/c and s=δ/M≤2t. If v·w≥s, take u=δw/(v·w). Its length is in [δ,M], giving half-gap b. Otherwise take |u|=M, v·u=δ on the closer side. Directions differ by at most arcsin s. The half-gap is at least b√[(1−s²)/(1+s²)] by bounding the sum of distances |u±bw| by twice their quadratic mean. Thus repeated angles are excluded and

    R ≤ c(1+8t²) < 1.

## 2. Quantitative rounding of B

Let mⱼ=max |λⱼ| over assignments, and Dᵢ be minus the log absolute determinant of the K by K Vandermonde with nodes exp(2iθᵢⱼ), columns normalized to unit length. Hadamard gives Dᵢ≥0. Averaging log lengths over uniform permutations gives

    Σⱼ E log(K|λⱼ|) = (2/n) Σᵢ Dᵢ.

Indeed every unordered chord length occurs twice with coefficient −1/n. Since Σ mⱼ ≤ R/c, Jensen bounds Σ log(Kmⱼ) by 8Kt². Thus Σ Dᵢ ≤ 4nKt² and each assignment loss log(mⱼ/|λⱼ|) has mean ≤8Kt². Crucially its **maximum** is ≤8nKt². Any chosen permutation extends via cyclic shifts to n permutations using every site-setting pair once. Their losses sum to n times the mean since the costs are additive. Every loss is nonnegative. Hence any assignment has 1−8K²t² ≤ S ≤ 1+8t² by AM–GM and exp(−x)≥1−x.

For two columns at one site with difference Δ in angles, Gram–Schmidt starting with those columns bounds their absolute correlation by √(2Dᵢ) ≤ 3Kt. This correlation equals |sin(KΔ)|/(K|sin Δ|). Consequently Δ is within 5Kt of h times an integer, using dist(y,πℤ) ≤ π|sin y|/2. Rotate each site's last B angle to zero. Rounding each row to that grid gives a permutation. Indeed two entries rounding together would differ modulo π by at most 10Kt and have correlation ≥2/π. All rotations here are changes of coordinates, preserving disks, parities after relabelling and the target modulus.

For each family of assignments round the generator lines according to the rounded sites, keeping lengths. The radius changes by at most 5nKt S ≤ K⁴t. If any two rounded lines coincide, the rounded radius is at least c_{K−1} S, where c_j=1/[j sin(π/(2j))]. We have c_{K−1}−c_K ≥ 1/(3K³) by integrating (x/sin x)' ≥ 2x/(3π) from π/(2K) to π/(2(K−1)) and multiplying by 2/π. The derivative estimate follows from sin x−x cos x=∫₀ˣ y sin y dy. This contradicts R≤c(1+8t²). Thus every assignment uses all K lines of the same grid modulo π. Changing one generator's assignment leaves its rounded line fixed. Swapping two labels k,l distinct from j at any two sites shows that rounded differences k−l agree across sites modulo π. Such j exists for every pair. Since label 0 was fixed at zero, all rows coincide after rounding.

Relabel the prefix by its rounded grid numbers 1,…,K−1, retaining chronological roles in the lift. The common prefix on A undergoes the same rotations and relabelling. Write θᵢⱼ=jh+eᵢⱼ on B, with eᵢ₀=0, ρ=max |eᵢⱼ|≤K⁴t. Its regular generator lines are jh modulo π. The kernel line of the lift at query n is exactly the line of one assignment for λ₀, since the free site kills query n.

## 3. Local estimates and the odd-register case

Here are uniform derivative bounds used below. Perturb a regular array in sup norm by z≤K⁻⁶. Each absolute sine in the denominator is ≥1/K. The first and mixed second derivatives of log length in directions of sup norm ≤1 are bounded by 2K² and 4K³ via cotangent and cosecant squared. Hence lengths are ≤2/K and the line angle, lifted continuously, has derivative ≤K. With a fixed or λ₀-following unit projection, angle differences have derivative ≤2K. A sum of any signed projections has first derivative bounded by K⁵ and mixed second derivative by K⁸. For example summing the exponential derivative estimates gives at most 2[(2K²+2K)²+4K³] for the latter. The same bounds hold for orthogonal projections. Near a regular peak all projections retain their sign since their initial absolute cosines are ≥sin(h/2)≥1/K and angle changes are ≤2Kz.

Regular signed vertices have radius c and directions midway between consecutive generator normals. At any such vertex making angle ≥h/2 modulo π from generator 0, the corresponding signed sum on B has length <1 and unit direction w with |v·w|≥1/(2K). Indeed the sum moves by ≤2K⁵ρ, and the lift kernel line by ≤Kρ. Its entries are bounded by S≤2. Applying the collinear centering in §1 to the *unscaled* signed sum times δ is feasible since 2Kδ+2δ ≤ r. Its length before multiplication by δ must be <c. When n is odd, K is even and every regular vertex has this separation. All generator lines retain their cyclic order under perturbation. Every vertex therefore retains its sign pattern, since these patterns change by a single sign flip at consecutive normal directions. A maximum of the norm occurs at a vertex. This contradicts R≥c. From now on n is even. The peak lines now coincide with the generator lines. Write Hₗ for support in regular direction lh. For every assignment on B,

    Hₗ < c for l≠0,   and   dHₗ[e] ≤ K⁸ρ² for l≠0.        (1)

These inequalities also preclude ρ=0.

The estimates through here use t≤K⁻¹² only. In particular K⁴t≤K⁻⁸ and the norm displacement 2K⁵ρ is at most 2K⁻³. For the directional estimate use the projection on v before normalizing the displaced vertex. Its absolute value is ≥ c sin(h/2)−2K⁵ρ−cKρ ≥ 1/(2K), and the vertex has length <1. The remainder uses t≤K⁻⁴⁰, in particular K¹³√t≤K⁻⁷ and K²⁷ρ≤K⁻⁹.

## 4. Controlling the alternative final query

Write bᵢ ∈ [−π/2,π/2] for the last A angles and b=max |bᵢ|. The prefix remains common. Each assignment's D₀ denominator has absolute value >1/c, else use its undivided product scaled to cδ as both center and perturbation. Both records then agree on the prefix and are within tolerance at the last query. Thus |λ₀|<c.

No |sin(jh−bᵢ)| with j≠0 is below K⁻⁴. Otherwise assign the final query to site i for Dⱼ. For a regular prefix the product of the other n−1 denominator factors in absolute value equals K/(2 sin(jh))≤K²/4, using the product of grid chords. The prefix perturbation multiplies that by at most exp(2K²ρ)≤2. The remaining factor is ≤4K⁻⁴. Thus the absolute denominator is ≤2/K². Use the undivided product scaled to δ as perturbation. Its line differs from that of any λ₀ by at most 2K⁻⁴+2Kρ modulo π (at regular prefix the difference is jh−bᵢ). Take as center the corresponding undivided generator-0 product of magnitude r/2 with signs oriented for positive projection. The half-gap divided by δ is at least cos(2K⁻⁴+2Kρ)/√(1+4t²)>c by quadratic mean. This contradiction proves the assertion even for an exactly vanishing denominator.

Let P denote prefix errors. Fix bᵢ and interpolate P to zero. Every sine is ≥K⁻⁴/2 and each log length has derivative ≤4K⁵ in any unit sup direction. Hence all lengths are ≤K⁵ throughout. For generator 0 use its actual bound c and exp(4K⁵ρ)≤2. For the others use the regular-prefix value sin(jh)/(K|sin(jh−bᵢ)|)≤K³ and the same factor. For each assignment define H to be support projected along its own λ₀ line, and J the transverse component of a signed sum attaining H. Then H,|J|≤K⁶, and changing P to zero changes H by at most K¹⁵ρ, using absolute-value Lipschitz continuity and the log and angle bounds. Use the same center of length r/2 and add or subtract δ times the signed sum of the tensors. Positivity holds since tK⁶<1/4. The half-gap divided by δ is at least

    H − 8K⁶ t² J².

Indeed put a=r/2 and bound each square root √[(a±δH)²+δ²J²] by a±δH+δ²J²/[2(a±δH)]. Every regular-prefix support thus satisfies H(0,bᵢ) ≤ c+K²⁰t, since 8K¹⁸t²+K¹⁵ρ≤K²⁰t.

At a regular prefix put f(x)=K|sin x/sin(Kx)|, f(0)=1, and G the geometric mean of f(bᵢ). Every f≥1. The geometric mean of generator-0 lengths is G/K by the grid chord identity. For j≠0 assigning the last setting to site i gives projected length sin(jh)|cot(jh−bᵢ)|/K. Select i minimizing f(bᵢ), put x=|bᵢ| and m=⌊x/h⌋. Maximize the 0 length and use this same i for each other generator. In K times the support, the pair j,K−j for m<j≤(K−1)/2 contributes at least

    sin(jh) sin(2jh)/(sin²(jh)−sin² x) ≥ 2 cos(jh).

This follows by taking the absolute value of the sum of cotangents after reversing the sign at K−j. At m≥1 discard lower pairs and use G≥f(x)≥K sin(mh). This exceeds 1+2Σ_{j=1}^m cos(jh) by at least 2(1−3/π)>0.08. Indeed dividing that regular contribution by sin(mh) gives cot(h/2)+cot(mh)≤(1+2 cos h)/sin h ≤3/h. The last bound follows from the Taylor bounds 1+2 cos h ≤3−h²+h⁴/12 ≤3−h²/2 ≤3 sin(h)/h. Since Kc=1+2Σ_{j=1}^{(K−1)/2}cos(jh), this contradicts the preceding regular-prefix bound. Thus m=0 and G≤1+K²¹t.

Each f(bᵢ)≤Gⁿ≤1+K²³t. Hence each |bᵢ|<h since otherwise f≥K sin h ≥2. On this interval

    1−1/f(x) = K⁻¹ Σ_{j=0}^{K−1} (1−cos((2j−n)x))
             ≥ 2(K²−1)x²/(3π²) ≥ x²/2.

Here the centered finite series is real and positive and all arguments are in [−π,π]. Thus b≤K¹³√t≤K⁻⁶. Also G≥1+b²/(2n) since at least one factor is ≥1/(1−b²/2) and all others are ≥1.

## 5. Converting the second path into the missing support inequality

Let bars denote averages over independent assignments. At regular prefix, average each pair j,K−j over the site assigned to the final query. The m=0 bound applies for every site. AM–GM for generator 0 then yields

    H̄(0,bᵢ) ≥ c + b²/(2K²).

By §3 every J on A has magnitude ≤K⁵(ρ+b) since at regularity it vanishes. The assumed improvement, the half-gap inequality and integration of the mixed derivative bound imply

    d_P H̄(0,0)[P] ≤ K⁸(ρ²+ρb) + 8K¹⁶t²(ρ+b)² − b²/(2K²)
                   ≤ K²¹ρ².

For the second inequality absorb K⁸ρb ≤ K¹⁸ρ² + b²/(4K²). The moving projection contributes zero derivative since the regular signed vertex is parallel to it. The derivative in the A last angles vanishes by the preceding minimum of the averaged support at zero. Consequently the prefix derivative equals the full averaged B derivative in direction 0, even though its last query differs. This proves

    dH̄₀[e] ≤ K²¹ρ².                                      (2)

Use of the equatorial game eliminates any need to compare two distinct last-query tilts.

## 6. Stability of the first variations

Let uⱼ=n⁻¹Σᵢeᵢⱼ. The averaged derivative of log length at j equals Σ_{k≠j} cot((j−k)h)uₖ by the zero row sum of cotangents. The averaged derivative of its line angle equals uⱼ−Σₖuₖ. In particular Σₗ dH̄ₗ=0 since all length derivatives sum to zero and the angular contributions cancel in pairs. Equations (1) and (2) give |dH̄ₗ|≤K²²ρ² for all directions.

First recover cross-site differences. For any l≠0, the derivative of Hₗ is a sum of independent per-generator assignment costs. Its maximum exceeds the mean by at most K²³ρ² by (1). Thus each generator's maximum exceeds its mean by at most that much. These derivatives are additive permutation costs (a constant plus a sum over assigned pairs). The cyclic-completion argument of §2 bounds the range for a single generator by K²⁴ρ². Orient its vector at regularity along jh. The derivative of its absolute projection is the signed projection of the vector derivative with the same sign across assignments. Compare assignments on directions l=1 and 2, separated by h. Inverting these two projections costs at most 2/sin h ≤ K in Euclidean norm per unit sup error. Vector derivatives thus differ by at most K²⁵ρ². Angular derivatives differ by at most K²⁶ρ² since regular lengths are 1/K. For any label k≠0 choose j distinct from k and 0, and compare assignments interchanging k and 0 at any two sites. Since eᵢ₀=0 this proves |eᵢₖ−uₖ| ≤ K²⁶ρ².

For completeness reconstruct the circulant inversion independently. Write m=(K−1)/2. Use centered offsets −m≤a≤m. At direction l,

    K dH̄ₗ = Σₐ [cos(ah) Σ_{k≠l+a} cot((l+a−k)h) uₖ − sin(ah)u_{l+a}].

On the frequency exp(2ipjh), 1≤p≤m, the inner convolution multiplies by −i(K−2p). Indeed Σ_{d=1}^{K−1} cot(dh) sin(2pdh) is K−2 at p=1 and decreases by two by the difference-of-sines formula and summing the resulting two cosines. Put A=csc((2p+1)h/2), B=csc((2p−1)h/2). The centered exponential sum at frequency (2p±1)h is (−1)ᵖ A or −(−1)ᵖ B, respectively. Substitution yields the multiplier

    i (−1)ᵖ [(K−2p)(B−A)+A+B]/2.

Its modulus is ≥1 since B≥A≥1. Negative frequencies are conjugate. Unitary discrete Fourier transformation gives ‖u−mean(u)‖₂≤ K‖dH̄‖₂≤ K²⁴ρ². Since u₀=0, we obtain ρ ≤ K²⁷ρ². This is impossible for 0<ρ≤K⁴t. The contradiction proves the bound.

## Scope of verification

The argument uses the signed-polygon perimeter inequality from [Ambrus and Grundbacher, Proposition 10 and proof of Proposition 1](https://arxiv.org/pdf/2502.13752#page=21), and the underlying measurement framework of [Phase XI](../phase11/COMPLEX.md). [Foucart](https://foucart.github.io/publi/OR_NonlinearQ_v3.pdf) treats worst-case nonlinear recovery under convex models. Neither the general geometric inequality nor the known GHZ phase construction is claimed as new. A literature screen does not settle priority for the quantitative two-path bound.

The [independent checker](proof.py) exercises exact arithmetic for small tangent systems away from floating-point rank tolerances, assignment completion and numerical stress on the witness construction. Run `OPENBLAS_NUM_THREADS=1 python -m phase14.proof` from the repository root with Python 3.12 and NumPy. [Results](proof.json) are diagnostics. No finite computation substitutes for the universal estimates. This work does not cover randomized expected losses, physical finite-shot sampling, zero radii, entangled query bases or the sharp transition.

### How to check the finite diagnostics

For each odd K from 3 to 31, the checker specializes the displayed matrix for K dH̄ to a finite field, deleting its final row and column. The reported prime p, primitive 4K-th root z modulo p and nonzero minor suffice to reproduce the rank lower bound. Map exp(iπ/(2K)) to z, so i maps to zᴷ. This is a homomorphism on the cyclotomic integer ring because p does not divide 4K and z has exact order 4K, hence satisfies the reduced cyclotomic polynomial. All inverted sine denominators stay nonzero. A zero complex minor would necessarily map to zero. Constant vectors are in the kernel by rotational invariance. Bad reductions can give false negatives. The first prime congruent to one for each order did not always work, so the recorded run starts the prime search at 4K·10007+1.

The cyclic-completion test uses one integer array per size n=2,…,7 with seed n, enumerating all permutations. The witness test uses uniform populations, n=2,…,5 and NumPy seeds 0,…,19 per size. Each draw uses a common perturbed prefix and two different final queries, explicitly checking coordinate responses, positivity, compatible scalar reports and target gaps using dense matrices. The stress ratio 0.001 lies outside the proved sufficient intervals. The trials exercise the witness algebra alone, with no minimax conclusion at that ratio. Recorded versions were Python 3.12.16 and NumPy 2.3.5. Run with assertions enabled.
