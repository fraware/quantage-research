# Phase-sensitive and phase-optimized cat fidelity under restricted controls

Exploratory mathematics, 25 December 2026. These are written proofs. [Numerical checks](complex_id.py) supplement the arguments. There is no Lean claim, device calibration, sampling guarantee or assertion of priority. The key distinction is whether the protocol must recover one prescribed quadrature or permit the target phase to vary after measurement.

## Model and conclusions

There are n ≥ 2 labelled qubits. Use independent copies of one arbitrary density matrix. Fix the exact computational populations p. Choose one representative x of every complementary pair and denote its conjugate word by x̄. Write

    zₓ = ρ[x,x̄],     rₓ = √(pₓ p_{x̄}),     Hₓ = (pₓ + p_{x̄})/2.

For target t and phase ψ the squared overlap with (|t⟩ + exp(iψ)|t̄⟩)/√2 is Hₜ + Re(exp(iψ)zₜ). Optimizing ψ gives Hₜ + |zₜ|. A measurement setting produces the full labelled probability distribution. Its report is any distribution at total variation distance ≤ εⱼ from that truth. Exact settings have εⱼ = 0. This is bounded deterministic error per distribution, with no probabilistic assumption. Keep the Z data exact and separate throughout, except for the explicit total-setting count.

| Question | Result |
|---|---|
| Arbitrary finite equatorial menus, including partial scans | Exact disk-constrained minimax formula for any real linear combination of real and imaginary parts, and an exact radius for one modulus |
| Fewest additional product bases after Z, uniformly over states | n for one prescribed phase, n+1 for the modulus or both quadratures |
| Fewest total product bases if Z need not be prescribed | n+1 for one phase, n+2 for phase-optimized fidelity |
| Minimal exact designs after Z | Site offsets plus a common phase scan, modulo signs and target relabelling. A single quadrature also fixes the sum of phases |
| Equal TV radius ε, n+1 additional settings and uniform populations | Among all fixed product menus, minimum worst-case absolute error for phase-optimized fidelity is min(2⁻ⁿ⁻¹, 2ε / [(n+1) sin(π/(2(n+1)))]) |
| Only the target has nonzero paired population product | With K ≥ 2 fixed product settings the optimal modulus error is min(r₀/2, ε sec(π/(2K))) |
| Small ε, positive populations | The same optimum holds on an explicit interval even allowing ε-dependent choices of n+1 fixed product bases, including biased protocols |

The finite-error claim allows arbitrary estimators and arbitrary fixed product menus. At large error even an uninformative design can tie by returning a constant. The finite-error optimum for adaptive menus remains open. The settings count uses exact probabilities and includes deterministic adaptive selection.

## 1. Scalar recovery under arbitrary menus

For any scalar target the optimal worst-case absolute error equals half the largest target difference for two admissible states capable of the same reports. Each pair forces this error by the triangle inequality. The midpoint of the infimum and supremum for a given report attains the upper bound. For fixed menus, common reports exist exactly when every pair of predicted distributions has TV distance ≤ 2εⱼ. Use their midpoint. The supremum over reports is essential. The diameter conditioned on a particular extra record might be smaller.

For a finite menu of arbitrary finite-outcome POVMs Mⱼ and Hermitian linear target W, the diameter itself is a semidefinite program. Maximize tr W(ρ−σ) over two positive matrices with diagonal p, subject to the above distances. An equivalent dual minimizes

    p·(u+v) + Σⱼ 2εⱼ [maxᵢ λⱼᵢ − minᵢ λⱼᵢ]
    subject to diag(u) ≥ W−B,  diag(v) ≥ −W+B,
    B = Σⱼᵢ λⱼᵢ Mⱼᵢ.

All coefficients are real and ≥ denotes positive-semidefinite order for matrices. This follows by assigning a zero-sum error vector of ℓ¹ norm ≤ 4εⱼ to each outcome difference. Its support function is 2εⱼ times the coefficient range. Restrict matrices to the support of p, since a zero diagonal forces its row and column to vanish. For exact settings impose equality directly. The common diagonal state gives strict feasibility on the reduced support and relative-interior errors, giving strong duality. Compact continuous menus have diameter equal to the infimum over finite submenus by the finite intersection property on pairs of states, also for continuous nonlinear scalar targets. This general formulation accommodates known interacting measurements at exponential dimension.

## 2. Exact reduction for arbitrary equatorial settings

Let θⱼᵢ be the local angle at site i in setting j. The measured observable at one site is cos θ X + sin θ Y. Let B act on complex vectors as a real-linear map,

    χⱼₓ = Σᵢ (1−2xᵢ) θⱼᵢ,
    (Bz)ⱼ = 2 Re Σₓ exp(iχⱼₓ) zₓ.

Bz is the vector of full parities. The entries of z belong to independent complex disks |zₓ| ≤ rₓ by positivity. Every such z is realized by keeping only these coherences, their conjugates and the diagonal. The resulting X matrix is a direct sum of positive two-by-two blocks. For an X matrix the probability of output word b in setting j equals

    2⁻ⁿ [1 + (−1)^weight(b) (Bz)ⱼ].

Every strictly lower support equatorial product has zero expectation. For two X states the TV distance is exactly half the absolute parity difference. For arbitrary states it is at least this large. Consequently the possible half-differences d relevant to worst-case recovery are precisely

    C = { d : |dₓ| ≤ rₓ,  |(Bd)ⱼ| ≤ 2εⱼ }.

Necessity follows from parity. Sufficiency uses opposite X states with coherences ±d. For w·d = Σₓ Re(conj(wₓ)dₓ), the minimax absolute error of the corresponding real linear functional is

    h(w) = max_{d∈C} w·d
         = min_λ Σₓ rₓ |wₓ − (B*λ)ₓ| + Σⱼ 2εⱼ |λⱼ|,
    (B*λ)ₓ = 2 Σⱼ λⱼ exp(−iχⱼₓ).

The dual uses the support functions of disks and intervals. Zero radii are deleted, zero tolerances give equalities and d=0 is relatively interior, so there is no gap. A minimizing λ applied to reported parities attains the bound. A constant diagonal contribution is added exactly.

**Modulus theorem.** Put L = max_{d∈C}|dₜ| = max_ψ h(exp(−iψ)eₜ), with eₜ the unit vector for the target pair. Then the minimax absolute error for Hₜ + |zₜ| is

    min(rₜ/2, L).

The modulus difference cannot exceed either rₜ or twice L. To attain it, scale a maximizing d until |dₜ| equals min(rₜ/2,L). For zero L the conclusion is immediate. Use ±d on all other pairs and 2dₜ, 0 on the target. These two X states have the same half-difference d and achieve the upper bound. This translation matters because opposite states have equal modulus. It proves sharpness for the scalar modulus, not Euclidean vector estimation.

**Control families.** For a partition with independent common rotations per group, attach each representative its vector of group imbalances. Orient each nonzero charge class up to simultaneous sign. A complete equatorial scan fixes the sum of zₓ for words in that orientation plus conjugates for reversed words, by Fourier extraction. For zero charge it fixes only the sum of real parts. Each partition has its own orientation. Intersect these linear constraints across any menu of partitions. This remains exact for the worst-case diameter even allowing arbitrary polar angles in each group at zero error. The cross product U[b,0] conj(U[b,1]) changes sign with b by column orthogonality. Exchanging input labels conjugates it. Thus the product for complementary coherence depends on output parity and the charge, up to a common magnitude. It is real for zero charge. The constructed X pairs agree on every labelled outcome. This also covers arbitrary adaptive choices from those families at zero error. For one nonzero class the linear dual is weighted Euclidean geometric-median cost after orienting the coefficients. For zero charge the fitted center is restricted to the real line. In particular a balanced charge-zero target can have undetectable imaginary coherence even when no other pair shares the class.

The disk-only reduction need not be exact for arbitrary *partial tilted* menus. For example take n=2 and uniform p. With a single product basis X ⊗ (X+Z)/√2, X states would identify ⟨XX⟩. The two valid states [I ± (XX−XZ)/√2]/4 have identical labelled data and opposite ⟨XX⟩ = ±1/√2. Here XX and XZ anticommute. Use the general formulation for this situation.

## 3. Exact cost and rigidity of minimal product menus

Use the local bit flips sending the target word to zero as a coordinate convention. They reverse the local equatorial angles on its ones. For group-restricted control this change need not be available physically. The following counts allow arbitrary site axes. One setting means a single product of binary local projective measurements, with all labelled outcomes.

A necessary linear span test applies even to the nonlinear target. Perturb the maximally mixed state by ± a sufficiently small traceless Hermitian matrix invisible to the settings, preserving the Z record when prescribed. If the phase-optimized overlap is unchanged in both directions, the change in Hₜ and both quadratures of zₜ must all vanish. Hence each component belongs to the measurement span by finite-dimensional duality. For an adaptive deterministic exact protocol, apply this test on the maximally mixed transcript. Perturbations invisible there generate the same transcript inductively.

Project the measurement operators onto Pauli strings with X or Y at every site. Each setting contributes at most one product tensor, the product of its projected local axes. Both target quadratures are proportional to the real and imaginary parts of (X+iY)⊗ⁿ, up to signs. Every nonzero real combination has real product rank at least n. Given fewer terms, assign each term a distinct site and contract there with a nonzero real vector perpendicular to its local factor. Every term vanishes. The target becomes a nonzero quadrature on at least one remaining site because each contracted complex scalar is nonzero. This also proves rank ≥1 for a single remaining site. Spanning both quadratures needs at least n+1 products, since otherwise a nonzero combination would eliminate one basis coefficient.

**All minimal settings are equatorial.** In a minimal representation with n terms for one quadrature all coefficients are nonzero. With n+1 terms for two quadratures any two coefficient columns in the two-row representation must be independent, since otherwise a combination eliminates both. At each site, deleting the factor there leaves products spanning both quadratures on n−1 sites, by contracting with X and Y. Their span has dimension at least n. Projecting on Z at the deleted site and X,Y elsewhere gives zero for the target. Thus the coefficient rows multiplied entrywise by the Z components belong to the nullspace of the deleted products. Its dimension is zero for n terms and at most one for n+1 terms. In the latter case two or more nonzero Z components contradict independence of the corresponding coefficient columns. One alone cannot cancel a nonzero product. All projected products are nonzero by minimality. Known diagonal observations contribute nothing to these projections. With no Z distribution provided, all-equatorial measurements miss the nonzero two-site ZZ component of Hₜ, forcing one additional setting for fidelity. A single Z basis suffices for that part.

**One prescribed phase, n additional settings.** Write θᵢⱼ with site index first for this argument. Exact recovery holds precisely when

    θᵢⱼ = aᵢ + bⱼ modulo π,  bⱼ distinct modulo π,
    cos(ψ − Σᵢ aᵢ − Σⱼ bⱼ − nπ/2) = 0.

Angles differing by π amount to outcome relabelling. Assign the n settings bijectively to the n sites. Use the product of equatorial axes perpendicular to the assigned factors as a full-support perturbation. It vanishes on every setting. Its target contribution is proportional to the displayed cosine with Σᵢ θᵢ,assignment(i) in place of the two sums. This cosine must vanish for every assignment. Comparing transpositions makes every additive two-by-two difference zero modulo π, yielding the additive representation. Duplicated bⱼ would reduce the number of projected products. Conversely a common scan after local offsets has real parity polynomial with frequencies n,n−2,…,−n. Multiplying by exp(−inφ) gives a degree ≤ n polynomial in exp(−2iφ). At n distinct sample angles the real nullspace is one-dimensional, spanned by ∏ⱼ sin(φ−bⱼ). Indeed polynomial root counting bounds the complex kernel by dimension one, and real-valued functions in one complex line are real multiples. Its top coefficient is exp(−iΣ bⱼ)/(2i)ⁿ. Removing the offset phase exp(iΣ aᵢ) yields exactly the stated test.

**Both quadratures or the modulus, n+1 additional settings.** Exact recovery now holds precisely for equatorial additive angles as above with n+1 distinct bⱼ and no sum constraint. Sufficiency follows from polynomial interpolation. For necessity write W=(X+iY)⊗ⁿ. Stack the two representations of Re W and Im W as Re W ⊗ X − Im W ⊗ Y = Re(W ⊗ (X+iY)). Each of the n+1 product terms acquires a final factor given by its two real coefficients with the second negated. This is a minimal single-quadrature representation on n+1 sites, so the preceding transposition argument applies to all sites. Restricting back gives additivity and distinctness.

An independent check uses complex interpolation. Put uᵢⱼ=exp(−2iθᵢⱼ). Combine the two representations into one complex decoder z₀ = Σⱼ λⱼ qⱼ from full parities on the complementary subspace. By varying each coherence and its imaginary part independently near zero, the weights tⱼ=λⱼ exp(iΣᵢ θᵢⱼ) satisfy

    Σⱼ tⱼ ∏_{i∈S} uᵢⱼ = 1 if S is empty and 0 otherwise.

For any ordering of sites let vₖ be the vector of products over the first k sites, k=0,…,n. The matrix of [vₖ,vₗ] = Σⱼ tⱼ vₖⱼ conj(vₗⱼ) is triangular with diagonal one, since k>l leaves a nonempty product. Thus the vₖ form a basis, even for complex t. Swap adjacent sites at positions k,k+1. Only vₖ changes. Its replacement v' satisfies [v',vₗ]=0 for l<k and [vₗ,v']=0 for l>k. Triangularity forces its coordinates below k and above k to vanish respectively. Hence v' is proportional to vₖ. Cancelling the common prefix shows that any two rows of u are proportional, proving additivity. Duplicates again contradict the rank bound.

For n≥2 the counts including Z are thus n+1 for the fixed positive cat and n+2 for the phase-optimized cat. These counts concern arbitrary populations, including the maximally mixed example. Degenerate fixed populations can cost less. In fact at uniform populations and **any fixed menu of at most n** product settings, a perpendicular product as above annihilates each setting using a distinct site, even with tilts. The maximally mixed state and (I + that product)/2ⁿ agree and differ by 2⁻ⁿ in optimized overlap. This exhausts the possible range at these populations.

## 4. Sharp conditioning at the minimal phase-optimized budget

Put K=n+1, c = 1/[K sin(π/(2K))]. As before let the target be the all-zero word after local relabelling. The Z record is separate and exact. Let r₀ be the target radius and r' the smallest radius of any other complementary pair. Each of the K additional settings has the same TV radius ε. Choose a fixed menu of arbitrary binary local projective product measurements and any estimator. Write E* for the infimum of their worst-case absolute errors for the optimized fidelity, at those fixed populations. Then

    min(r₀/2, 2εc, c r') ≤ E* ≤ min(r₀/2, 2εc).

Thus the optimum is exact for every ε when r' ≥ r₀/(2c), in particular for uniform populations. With all populations positive it is exact at least for 2ε ≤ r'. In the strict regime

    0 < 2εc < min(r₀/2, c r')

the only optimal designs are equatorial regular scans bⱼ = jπ/K, j=0,…,K−1, up to local offsets, outcome relabellings and setting permutations. Neither the lower bound nor uniqueness requires zero-error consistency of the competing protocols. The chosen design can depend on ε and p. The comparison excludes adaptive menus at positive ε.

**Upper bound and arbitrary exact scans.** By Section 3 an exact design on all states has distinct nodes bⱼ modulo π after absorbing site offsets into the coherences. This leaves all radii unchanged. There are K real spectral parameters. Their linear map to K real parities is invertible. Write q(φ) = Σ_{m=0}^n Cₘ exp(i(n−2m)φ), with C_{n−m}=conj(Cₘ), C₀ the target coherence in this convention. The unique complex top-coefficient decoder and its real-error norm are

    λⱼ = exp(−in bⱼ) / ∏_{k≠j} [1−exp(−2i(bⱼ−bₖ))],
    R = max_{sⱼ=±1} |Σⱼ λⱼ sⱼ|.

These follow by Lagrange interpolation at zero and the vertices of a real cube. The row absolute sum is generally a loose bound for real errors. For TV radius ε, each parity error is at most 2ε. Thus the modulus risk is at most 2εR by the reverse triangle inequality, also at most r₀/2 by returning the midpoint.

**Geometric lemma.** For arbitrary complex numbers λⱼ and R as above,

    R ≥ c Σⱼ |λⱼ|.

The planar zonotope Σⱼ [−λⱼ,λⱼ] has at most 2K sides, perimeter 4Σⱼ |λⱼ| and radius R about zero. Its perimeter follows by adding the two edges parallel to each segment, combining parallel segments first. A polygon in a radius R disk with at most 2K sides has perimeter ≤ 4K R sin(π/(2K)), with equality only for the regular polygon in the nondegenerate case. For collinear segments the inequality is direct. On the regular scan |λⱼ|=1/K and their directions modulo π are equally spaced since the phase of each denominator factor is π/2−(bⱼ−bₖ) modulo π. The zonotope is regular, so R=c. This establishes the upper bound.

**Dual product constructions for an arbitrary menu.** Let θᵢⱼ denote the azimuth at site i in setting j. Let gⱼ be the product of the local transverse Bloch lengths. For fixed diagonal and X states the parity map B gains row factors gⱼ. Every output difference still has the parity sign pattern, even with tilts. Indeed, coherences connect words differing at every site and only a full product of transverse factors contributes to their statistics. Hence the X-state construction of Section 2 remains a lower bound with those row factors.

If a setting has gⱼ=0, any equatorial product has zero overlap with it. If two settings have identical azimuth modulo π at any site, an equatorial axis perpendicular there annihilates both. In either case use distinct remaining sites to annihilate all other settings. Such a product T of equatorial axes has every antidiagonal entry of modulus one. Its scaled antidiagonal is invisible to the whole menu. Choosing amplitude min(r₀/2,r') in the modulus translation gives at least the claimed bound.

Otherwise, for each j assign the K−1 other settings bijectively to the n sites by σⱼ. Construct

    Tⱼ = ⊗ᵢ M(θᵢ,σⱼ(i) + π/2),      M(θ)=cos θ X + sin θ Y,
    Aⱼ = gⱼ ∏ᵢ sin(θᵢⱼ − θᵢ,σⱼ(i)),    Dⱼ = Tⱼ / (2ⁿ Aⱼ).

The parity response of Dⱼ is exactly the jth unit vector by Pauli orthogonality. Every antidiagonal entry of Dⱼ has modulus 2⁻ⁿ/|Aⱼ|. Write λⱼ = Dⱼ[0,1…1], and choose each assignment to minimize |Aⱼ|. These matrices need not themselves be states.

**Vandermonde step.** For each site i put uᵢⱼ = exp(2iθᵢⱼ). The modulus of the Vandermonde determinant on these K unit-circle points is at most K^(K/2) by Hadamard, with equality only at a regular K-gon by orthogonality and the geometric sum. Since |uᵢⱼ−uᵢₖ| = 2|sin(θᵢⱼ−θᵢₖ)|, averaging log products over uniform assignments gives

    Σⱼ log |Aⱼ| ≤ Σⱼ log gⱼ + (1/n) Σᵢ Σⱼ Σ_{k≠j} log |sin(θᵢⱼ−θᵢₖ)|
                 ≤ K log K − Kn log 2.

Thus the geometric mean of |λⱼ| is at least 1/K, so Σⱼ |λⱼ| ≥ 1 and R ≥ c. This argument does not assume additivity of the angles or invertibility on the full antidiagonal space.

**Physical attainment of the lower bound.** Take signs maximizing R. Put

    a = min(r₀/2, 2εR, c r'),     D = (a/R) Σⱼ sⱼ Dⱼ.

The target entry has modulus a. Every nuisance entry has modulus at most (a/R) Σ |λⱼ| ≤ a/c ≤ r'. The absolute parity responses are a/R ≤ 2ε. Apply the modulus translation in Section 2 to the entries of D. The two positive X states have the prescribed diagonal, admit common reports and differ by 2a in optimized fidelity. This proves the claimed finite-noise lower bound. For an additive equatorial scan λⱼ here necessarily coincides with the earlier decoder up to the common offset phase, because its parity response is a coordinate vector. In particular with uniform populations **each** distinct additive scan has exact risk min(2⁻ⁿ⁻¹,2εR).

**Consequence for the abbreviated [X09](../phase10/THRESHOLD.md) phase scan.** On the grid bⱼ=2πj/[n(n+1)] with K=n+1 samples a corrected interpolation recovers the top coefficient exactly in the absence of error. Its intrinsic absolute-error amplification is nevertheless superexponential. For m=⌊n/2⌋, the product formula and |sin x| ≤ |x| give

    R ≥ |λₘ| ≥ [n(n+1)/(4π)]ⁿ / [m! (n−m)!].

The first inequality follows by averaging squared norms over signs. In fact

    R ~ [n(n+1)/(2π)]ⁿ / n! ~ [e(n+1)/(2π)]ⁿ / √(2πn).

To see this replace all sines in the denominator by their arguments. The error in the log of each product is O(1/n) uniformly in j, since n factors have arguments O(1/n) and log(sin x / x) = O(x²). Summing the resulting absolute values uses Σⱼ 1/[j! (n−j)!] = 2ⁿ/n!. The directions of λⱼ modulo π lie in an arc of length 2π/(n+1). Choosing signs to project toward the midpoint gives R ≥ cos(π/(n+1)) Σⱼ |λⱼ|, proving the equivalent by Stirling's formula. For n=7 the calculated R is about 986.97 versus 0.64073 on a regular scan. At uniform populations this comparison concerns the initial slope before saturation, with absolute error bounded throughout by 2⁻ⁿ⁻¹. This assesses the information content of the angles even after changing the estimator. It makes no claim about historical experiments or a model that suppresses nuisance frequencies.

**Equality conditions.** In the strict regime the exceptional zero or duplicate cases give strictly higher error. Optimality requires R=c, Σ |λⱼ|=1 and equality at every step of the Vandermonde argument. All axes must be equatorial, and each site's points uᵢⱼ must form a regular K-gon. For each fixed j every assignment must give the same log product. Comparing permutations that exchange the settings k,l ≠ j assigned to two sites shows that the rows of the log-distance array (sites by k ≠ j) differ by constants. Their sums coincide by regularity, so the rows coincide. The labelled unit-circle points thus have identical pairwise chord distances at every site. Three noncollinear points determine the isometry relating the configurations, which fixes the circle center. It follows that θᵢⱼ = aᵢ ± bⱼ modulo π for a regular common scan, with the sign depending on the site.

If both signs occur, the target frequency is n−2m where m is the number of reversed sites, 0<m<n. Flipping one positive and one negative site in the target word gives another word with the same frequency. For n>2 the new pair is distinct and can cancel the target coherence up to min(r₀/2,r') after offset phase adjustment. For n=2 the frequency is zero and an imaginary target coherence after phase adjustment is invisible. Either gives strictly higher risk. All signs therefore agree, which proves uniqueness as claimed.

**Sparse and near-cat regimes.** For any number J ≥ 2 of fixed product settings, let α=π/(2J) and S=Σ_{x≠0} rₓ. An independent pair of bounds on the optimal modulus error E*(J) is

    min(r₀/2, ε sec α) ≤ E*(J) ≤ min(r₀/2, (ε+S) sec α).

Indeed the azimuth sums, considered modulo π, leave a gap of length at least π/J. Put a target-only half-difference in the direction corresponding to the gap midpoint. More precisely choose its argument to be the negative of that midpoint. The absolute parity responses are at most twice its modulus times cos α, even for tilted settings. Translation as above realizes the lower bound. Conversely use equatorial settings with total phases equally spaced modulo π. Any half-difference has a measured direction within α of its target projection maximum. The competing terms contribute at most 2S to that parity, so its target modulus is at most (ε+S) sec α. Apply Section 2. Thus at S=0, including states supported only on the two cat words, the error is determined exactly. When J=K=n+1 the regular scan already has equally spaced total phases since n jπ/K ≡ −jπ/K modulo π. With only one setting a perpendicular target direction always gives error r₀/2.

At K=n+1 the product construction gives another lower bound even when some competing populations are small. Put t=min(2ε,r'). The construction at parity budget t gives a target entry of modulus ct, unless the cap already binds. Add a target-only entry of the same phase and modulus ε−t/2, stopping at r₀/2. This takes at most the remaining parity budget, including in the singular case where the first entry came from an invisible product. Hence

    E* ≥ min(r₀/2, ε + (c−1/2) min(2ε,r')).

For intermediate populations the upper and lower bounds can differ. The exact disk optimization of Section 2 still applies to any specified equatorial menu.

**Comparison with a prescribed phase.** With n additional settings the corresponding fixed-phase optimal risk is min(r₀, ε) for all populations. Two opposite X states supported off the diagonal only at the target, with coherence ± exp(−iψ) min(r₀,ε), give the lower bound for every product menu by the parity difference formula. For the upper bound use bⱼ=ψ/n+jπ/n, j=0,…,n−1. Averaging parities with alternating signs and dividing by two recovers Re(exp(iψ)z₀) by a geometric sum, with absolute error at most ε. The constant diagonal midpoint gives the other bound.

## 5. Comparisons and checks

Primary literature checked on 25 December 2026, in addition to the [Phase X comparison](../phase10/PRIOR.md).

- [Van Kirk et al., Appendix B, Proposition 1](https://arxiv.org/pdf/2212.06084#page=16) characterize the common-rotation span. [Gulácsi et al., Eq. 11](https://arxiv.org/pdf/2502.09706#page=4) recover sums of antidiagonal entries at fixed imbalance from a phase scan. [Hashemi Rafsanjani et al., Eq. 4](https://arxiv.org/pdf/1208.2706#page=2) give the X-state disks. The intersection with deterministic full-distribution uncertainty and the translation for a single modulus combine these ingredients.
- [Keith et al., Fig. 4](https://arxiv.org/pdf/1803.08245#page=8) treat partial identification through semidefinite optimization. [Foucart, Theorem 1 and §2.3](https://arxiv.org/pdf/2512.20826#page=3) studies worst-case recovery of sup-linear targets including deterministic measurement errors. [Seshadri et al., §§ on affine estimation](https://arxiv.org/pdf/2112.07947#page=3) analyze near-optimal statistical confidence in quantum fidelity estimation. Generic convex duality and midpoint recovery are established methods. Our TV parameter is an assumption on actual distribution errors, not a confidence level.
- [Gühne et al., Observation 1](https://arxiv.org/pdf/0706.2432#page=2) already supply the n-angle construction for one quadrature. [Zhou et al., Theorem 4](https://arxiv.org/pdf/1902.07496#page=8) give a linear lower bound in their symmetric setting model. [Zhao et al., Eqs. 14–15](https://arxiv.org/pdf/1902.07869#page=3) use subsets of phase settings for witnesses. [Labib et al., §II](https://arxiv.org/pdf/2604.27824#page=3) exploit a sparse oscillation spectrum. We allow all harmonics consistent with a density matrix.
- [Comon and Ottaviani, Proposition 3.1](https://arxiv.org/pdf/0909.4865#page=5) give symmetric real rank d for a degree-d binary form with d distinct real roots. This already covers the symmetric quadrature polynomial Re(exp(iψ)(x+iy)ᵈ). Here the real product factors may differ across sites. The paired quadrature tensor is also the real multilinear map multiplying n complex numbers, with real and imaginary parts its two output coordinates. The rank comparison therefore extends beyond quantum measurement design.
- The planar signed-sum inequality is a geometric input. See [Ambrus and Grundbacher, arXiv:2502.13752v2, Proposition 10 and the proof of Proposition 1](https://arxiv.org/pdf/2502.13752#page=21). Their polygon bound and zonotope method precede this work. The candidate contributions here are the rigidity of minimal product menus and the product-assignment lower bound for arbitrary noisy menus and its sharp equality conditions under physical state constraints. A targeted search for phase-optimized GHZ fidelity, setting complexity, trigonometric design, information-based recovery and signed vector sums does not settle historical priority.

For the numerical primal bounds, intersect each disk's equally spaced tangent half-planes and scale the solution by cos(π/Q) for Q sides. This fits the original disks and retains all homogeneous slab constraints. For upper bounds evaluate the original dual expression using the resulting slab multipliers. Sampling D directions across a half turn needs at most a sec(π/(2D)) correction for the largest projection, by central symmetry. These are geometric error controls in exact arithmetic. The implementation uses floating point with feasibility checks.

Run `OPENBLAS_NUM_THREADS=1 python -m phase11.complex_id` from the repository root with NumPy and SciPy. The checks compare analytic constructions with direct density matrices and labelled rotations, linear programs on polygonal approximations, Fourier row calculations, perturbed menus and known controls. Computations are floating-point diagnostics. They do not prove the continuum arguments or validate physical realizability. The uniform populations used for sharp noise saturation allow only small target coherences at large n. Their role is mathematical, not a model of successful cat preparation.
