# A sharp biseparable threshold for a partial phase scan

This analysis followed inspection of the assessments for X08 and X09. It is an exploratory written argument. It concerns exact population quantities with ideal local bases. No claim is made about the provenance of any measured data, an error in any historical experiment or priority. The scanner did not infer this result unaided.

## Why an absolute oscillation amplitude is insufficient

For n≥2 put P=p(0ⁿ)+p(1ⁿ), q(φ)=⟨(cos φ X+sin φ Y)⊗ⁿ⟩. The positive cat fidelity is P/2+Re ρ[0ⁿ,1ⁿ]. Optimizing its relative phase replaces Re with absolute value. The phase-optimized fidelity is also bounded by 1/2 for every biseparable state since the cat has equal Schmidt coefficients across every nontrivial cut. A mixture over cuts obeys the same bound by convexity.

[X08](references.md) reports (P+q(0))/2 as a lower bound. On a Bell pair tensored with a plus qubit, P=1/2 and q(0)=1, so it reports 3/4 at true fidelity 1/2. For the standard state-independent correction use max(0,P+(q(0)−1)/2). Every other complementary pair contributes at most its diagonal mass to parity, by positivity. Leakage accounts for the missing (1−P)/2. This lower bound is attained for fixed P,q(0) whenever it is positive by allocating the other pairs their maximum real coherences. The erroneous score has exact biseparable ceiling 3/4, using the corrected inequality and q(0)≤1 or by the product calculation below. The ACE preparation model could impose further restrictions.

[X09](references.md) uses θⱼ=2πj/K, φⱼ=θⱼ/n, 0≤j<K with K≥3. Its score is

    S = P/2 + |mean_j q(φⱼ) exp(−iθⱼ)|.

The Bell-plus example has q(φ)=cos(2φ)cos φ for n=3. With K=8, S≈0.548662. Even phase optimization does not correct this discrepancy. Other complementary pairs have frequencies n−2m. Those frequencies need not integrate to zero over the short interval. This is a property of the specified estimator on the unrestricted state space. Finite shot bias in a modulus is another issue.

## Sharp ceiling

Define for 1≤m≤floor(n/2), ν=1−2m/n and D(t)=mean_j exp(itθⱼ). Then

    max over biseparable states S
        = 1/2 + (1/4) max_m (|D(ν−1)|+|D(ν+1)|).

**Proof.** Replace the absolute value by maximization over β of the real part after multiplication by exp(iβ). Each resulting Hermitian observable has endpoint diagonal entries 1/2, other diagonal entries zero and complementary off-diagonal coefficients h_m=mean_j exp(iνθⱼ)cos(θⱼ−β), for words of weight m. In particular |h₀|=1/2 because K≥3. The two exponentials give max_β |h_m|=(|D(ν−1)|+|D(ν+1)|)/2 by phase alignment. Write M for the largest such value over interior weights. It is at most one.

For a fixed cut, decompose each side into orthogonal spans of a word and its bitwise complement. Each tensor product of two spans is invariant. The expectation of a product state is a convex combination over these blocks of normalized product expectations. This also handles general biseparable mixtures by linearity at fixed β. A block excluding the endpoints has operator norm at most M, below or equal to (1+M)/2.

In the block containing 0ⁿ and 1ⁿ let x and y be the probabilities of the local zero words. The expectation is at most

    [xy+(1−x)(1−y)]/2 + 2(1/2+M)√[x(1−x)y(1−y)].

With u=2x−1 and v=2y−1 this is (1+uv)/4 + (1/2+M)√[(1−u²)(1−v²)]/2. Use uv+√[(1−u²)(1−v²)]≤1. The bound is (1+M)/2. Choose the maximizing cut m, β aligning the two exponentials, and x=y=1/2. The two local phases have independently selectable sum and difference, attaining both complementary terms simultaneously. This proves equality. For X08 the same proof uses h_m=1/2 for every m. The [constructor](threshold.py) computes explicit saturating states and independently evaluates their product parities.

At n=3, K=8, the exact maximum is approximately 0.6586911257. The product of a one-qubit cat of phase 7π/24 and a two-qubit cat of phase π/12 attains it. At n=2 the interior harmonic is constant and the threshold stays 1/2. For fixed K≥3, taking m=1 and n growing gives a limiting lower bound of 3/4 on the supremum. Even increasing K to infinity at fixed n>2 leaves a positive term by the integral of a noninteger frequency. More shots on this grid do not restore the half threshold.

## Repairs and constraints

For ideal phase-zero fidelity the n angles φⱼ=jπ/n with alternating signs isolate twice the real endpoint coherence. This standard construction is described in [the literature review](PRIOR.md). For phase-optimized fidelity, use n+1 angles φⱼ=jπ/(n+1). The coefficient mean_j q(φⱼ)exp(−inφⱼ) then isolates the endpoint coherence up to conjugation by orthogonality of roots of unity. Keep its real part for the phase-zero contract. These identities hold at population level. Use confidence bounds on both quadratures before applying an entanglement threshold.

For archived partial-grid data the n+1 complex Fourier coefficients are linearly recoverable if K≥n+1, since the nodes exp(−2iφⱼ) are distinct and the resulting Vandermonde matrix has full column rank. [decoder](threshold.py) checks this inversion. The absolute row sum of the computed pseudoinverse decoder at K=8 grows from 1.42 at n=3 to about 998 at n=7. This is an upper bound on error amplification for this decoder. The full-period grid keeps the corresponding sum at one.

A biseparable threshold is a statement about exact means. Neither a sampled estimate above a threshold nor an uncalibrated measurement implies entanglement. Calibration, confidence and multiplicity must be addressed separately. The repaired formulas here were tested against independently constructed projectors and tensor-product measurements. The original source repositories were not modified.

## Sharp ceiling across register lengths and scan sizes

For t=2m/n in (0,1] the sum of magnitudes entering the ceiling is

    sin(πt) [csc(πt/K) + csc(π(2−t)/K)] / K.

This follows from the finite geometric series. Each cosecant divided by K decreases as K increases for fixed t, since sin(x)/x decreases on (0,π). At K=3, expanding sin(3x) with x=πt/3 and its companion 2π/3−x reduces the expression to

    (2/√3) sin(2π(1−t)/3).

Consequently the uniform sharp ceiling is **1/2 + 1/(2√3)**. Equality holds for n=8, m=1, K=3. Even in the dense scan limit, t=1/6 at n=12, m=1 gives a ceiling at least 1/2 + 9/(11π), above 3/4. The integration interval itself matters.

[Han and Kye, Theorem 3.3](https://arxiv.org/pdf/1510.03620#page=8) supply a more general X-shaped witness criterion. For T I minus the fixed-β observable their pair inequalities for the endpoint and any interior block read (T−1/2)+T ≥ 1/2+|h_m|. The interior-only inequalities hold at T=(1+M)/2 since M≤1. This recovers the same bound even for PPT mixtures. The contribution examined here is the scan-specific sharp evaluation and saturating construction. The general positivity principle predates this study.
