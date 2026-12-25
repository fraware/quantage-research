# Which observable can the available controls distinguish?

Written results for labelled binary readout of independent copies. The [literature comparison](PRIOR.md) describes the known measurement span, spectral sums, X-state positivity and general optimization baselines. Here we derive the diameter for a **union** of control families, its graph characterization for two families and a finite bias version. These are analytical consequences of standard tools. We have not established priority.

## Model

Fix computational populations p and choose one word x from each pair {x, complement x}. Write cₓ = Re ρ[x,complement x], rₓ = √(pₓ p_complement x). Consider a real target w·c plus any known function of p. Positive cat fidelity uses a single coefficient one and half the target population as the known term. For each allowed partition of the sites, each group receives an arbitrary common one-qubit basis rotation. The groups are independently controllable within this partition. One copy experiences one chosen partition, with no composition of distinct partitions before readout. Retain the full labelled bitstring.

For a partition, group the pairs by the vector of group sizes minus twice their counts of ones, modulo simultaneous sign. Let A stack the class indicator rows of all partitions. With all equatorial angles available, parity expectation is a trigonometric polynomial. Taking the even part under simultaneous angle reversal and extracting cosine coefficients recovers the sums A c, including the zero-charge constant after dividing by two. Conversely, for real changes only on complementary entries, equality of these sums implies equality of every bitstring distribution. Orthogonality of the columns of a two-by-two unitary makes its two row cross products negatives of one another. Within each group the product depends only on output parity and the input count. Simultaneous charge reversal conjugates the product, leaving its real part unchanged. Equality for every setting persists under adaptive choices by conditioning on past observations.

## The diameter theorem

The largest target difference for two indistinguishable states with these populations is

    D = 2 max { w·d | A d = 0, |d| ≤ r }
      = 2 min_λ Σₓ rₓ |wₓ − (Aᵀλ)ₓ|.

Indeed half the difference of real coherences satisfies the primal constraints by positivity of every two-by-two principal submatrix. For any feasible d, fill two matrices with diagonal p, entries ±d on complementary pairs and zeros elsewhere. They are direct sums of positive two-by-two blocks. They realize a difference 2w·d and are indistinguishable under all the settings above. The dual follows by linear programming duality, or minimizing the support of the box after subtracting a row combination. This describes the worst case **at fixed populations**, not the diameter conditional on arbitrary additional common data. With one partition this reduces to the weighted median formula in PRIOR.md.

For an uncertainty model where the **summary** differences satisfy |A(c−c′)|≤2ε entrywise, replace A d=0 by |A d|≤ε. Add ε·|λ| inside the dual minimum. The same proof works for these summaries. It does not imply equality of full distributions within any specified statistical distance. The estimator λ·y for bounded errors |y−A c|≤ε has worst-case absolute error at most D/2 by the triangle inequality. Opposite extremizing states admit common reported y=0, forcing this error for every estimator. Thus the minimax statement includes nonlinear estimators. There is no finite-shot confidence claim unless the experimental data establish a simultaneous error event.

## Two control families give a network

Construct a bipartite multigraph whose vertices are the classes of the two partitions. Each complementary pair joins its two classes and carries capacity rₓ. Parallel edges matter. Reverse the sign of one block of rows in A to obtain an oriented incidence matrix. The feasible d are signed circulations. For target edge e with endpoints u,v,

    D(e) = 2 min(rₑ, minimum u–v cut capacity after removing e).

A nonnegative flow on e has to return through the rest of the graph. Every capacitated return flow closes such a circulation. The max-flow min-cut theorem gives equality, with signed edge capacities represented by two antiparallel arcs and cancellation of counterflow. For positive radii the identifiable individual targets are exactly the bridges. Zero radii are known and may be deleted. In particular individually ambiguous settings may jointly fix a target.

Example with three sites and representative words 000,001,010,011. Partitions (0,0,1) and (0,1,0) respectively merge the last two pairs and pairs 001,011. Neither alone identifies c₀₁₁. The first reveals c₀₁₀+c₀₁₁, the second reveals c₀₁₀ alone. With uniform populations the individual diameters are both 1/4 and the joint diameter is zero. The [planner](diameter.py) also checks arbitrary small menus by subset enumeration. This minimizes complete control families, not the number of phase settings, copies or pulses.

## Minimal number of product settings with selective phases

Assume a separate Z distribution and arbitrary local projective product bases with labelled outcomes. For uniform exact identification of a positive cat fidelity at least n additional bases are necessary for n≥2 and n suffice. A product setting contributes only one tensor of full support in the X,Y subspace, the product of its n projected Bloch axes. Every other statistic from that setting has a missing site or is proportional on this projection. Z contributes zero. The real target tensor is proportional to the real part of a product of X ± iY factors. If fewer than n real product tensors span it, assign a different site to each proposed tensor and contract there with a nonzero real two-vector orthogonal to that tensor's local factor. Every proposed tensor vanishes. The target becomes the real part of a nonzero complex multiple of the remaining product. At least one site remains, so the real and imaginary quadratures are independent and this tensor is nonzero. The contradiction gives the lower bound. If a target is outside the measurement span, opposite small traceless Hermitian perturbations of the maximally mixed state witness non-identification. This also covers a deterministic protocol choosing settings adaptively from exact probabilities along the maximally mixed transcript. The standard n equatorial angles with angle signs reversed on the target's ones achieve equality by Fourier cancellation. This argument is restricted to product projectors, and does not apply to the interacting protocol in ROBUST.md. No novelty claim for the product bound.

## Verification scope

The Python implementation solves the noiseless finite LP and checks primal feasibility and dual tightness numerically. A separate weighted median check, explicit positive matrices and 360 labelled unitary comparisons supplement the proof. [Lean](../formal/Identifiability.lean) checks only the scaled integer single-class interval, diameter, attainable endpoints, aggregation, leakage and decision arithmetic. It does not formalize density matrices, reachability, linear programming duality, product rank or the control Hamiltonian.

## Even allowing arbitrary product settings in place of Z

The same n+1 total lower bound holds for the full phase-zero projector, n≥2. Suppose n bases suffice. Their full XY product projections all enter its expansion with nonzero coefficients by the contraction argument. At any site i, delete that site's factor from each projected product. The n resulting tensors are independent. Indeed their span contains both real quadratures of the remaining complex product by contracting the target against X and Y at i. If the dimension were ≤n−1, choose a basis from the products. Some nonzero combination of the two quadratures kills the first basis coefficient. This would express a quadrature of rank at least n−1 by at most n−2 products, impossible by the same contraction argument, including for one remaining site.

Project now on Z at i and XY elsewhere. The target has zero such projection. Independence forces every local Z component at i to vanish. Applying this at all sites leaves only equatorial measurements. Their span misses the target's nonzero two-site ZZ component. This contradiction proves the assertion. The upper construction already uses n+1 bases. This claim concerns exact probabilities and independent local axes, with no promises on states. In the bounded-summary formula above the known diagonal term is always added separately.

Compare [Zhou, Guo and Ma, Theorem 4](https://arxiv.org/pdf/1902.07496#page=8) for symmetric measurement complexity and [Blekherman and Sinn, Theorem 2.2](https://arxiv.org/pdf/1511.07044#page=8) for rank of hyperbolic binary forms. Symmetric rank alone would not exclude decompositions using different factors at different sites. No priority claim follows from this comparison.
