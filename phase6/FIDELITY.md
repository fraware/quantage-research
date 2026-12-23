# What can the inferred ring observable certify?

This analysis concerns the [implemented ring score](SCIENCE.md), independently of the [spatial discrepancy](CURRENT.md). Write N for a positive multiple of four. Use exact population probabilities. On a shot let sᵢ=(−1)^i(2xᵢ−1), with binary occupation xᵢ. The checkerboard subspace is the span of the two words with all sᵢ equal. Write p for its population. The ring code gives

    S = Var(Σᵢ sᵢ)/N + Σᵢ Cov(sᵢ,s[(i+N/2) mod N])/N.

Here subscripts wrap around modulo N. Each displacement appears once plus a repeated antipodal displacement. The normalization is N+1. The reference is the equal positive checkerboard superposition. Its orthogonal negative counterpart has the same diagonal probabilities.

## A conditional certificate from one setting

Every non-checkerboard word has |Σ sᵢ|≤N−2. Dropping the squared mean in the variance and bounding each covariance by one gives

    S ≤ N+1 − [4(N−1)/N](1−p).

For cyclically invariant measurement probabilities the sharper coefficient 4 is valid. In fact it suffices that antipodal occupation means agree. Then dropping the subtracted antipodal products of spin means gives an upper bound because these products are nonnegative. For each non-checkerboard word with one minority spin, the squared-sum deficit divided by N is 4−4/N and the antipodal deficit adds 4/N. For d minority spins from 2 through N/2, the first deficit alone is 4d(N−d)/N≥4. Averaging proves the claim. The coefficient is attained by uniformly moving the single defect over both checkerboard backgrounds.

Let η bound the population of the negative checkerboard superposition. The desired plus fidelity (overlap probability) is then at least max(0,1−(N+1−S)/gap−η), with gap chosen as above. The default η=1 gives no positive guarantee. If the state is supported in the +1 sector of a symmetry interchanging the two words, η=0. Commutation of a density matrix with that symmetry alone is insufficient. We have not proved symmetry-sector preservation for the simulated pulse, noisy evolution or hardware.

## A second setting removes the symmetry assumption

Let P project onto the checkerboard subspace, and Q=(I+X⊗…⊗X)/2 onto even global X parity. P commutes with Q because global bit flip exchanges the checkerboards. PQ is the rank-one projector onto the positive superposition. Consequently

    F₊ ≥ max(0, Pr(Z checkerboard)+Pr(X parity even)−1).

The bound is sharp given these two probabilities because all four joint eigenspaces are nonempty. This uses a separate X-basis measurement on identically prepared copies. It is not a request for simultaneous incompatible local measurements.

[Implementation](fidelity.py) uses a one-sided Hoeffding radius per observed frequency. For fixed shot counts m and failure probability δ, choose k with 2^k>2/δ. Round √(7k/(20m)) upward on a decimal grid. Since ln 2<0.7, each upper deviation probability is below δ/2. Union bounding and subtracting the radii gives joint confidence at least 1−δ with independent, identically distributed measurements within each setting and a common state. As an illustration, 1000 successes out of 1000 in each setting give a lower confidence bound of about 0.894 at 99%. These are example counts. We have no measured fidelity, no hardware basis-change demonstration and no calibration bound. Never substitute a fitted plug-in score directly for population S.
