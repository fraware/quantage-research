# Exact causal risk for every copy budget

In the [four-state experiment](ADAPTIVE.md), for any width at least three, a uniform prior and h ≥ 0 fresh ideal copies, the minimum average error over causal policies choosing one product X/Z setting per entire shot is

    2^(-h) − 4^(-h)/4.

In particular the policy repeating XZZ until the first nonzero outcome and switching to XXX on evidence of the cat pair is optimal at **every** horizon. Width reduction, ideal state definitions and the fixed-schedule exponent are as in the linked experiment. This theorem concerns the specified prior, setting family and states.

## Lower bound by induction

Write V_h(p) for the minimum **unnormalized** error with four nonnegative masses p in P,L,C,D order. For any one fixed policy, including its terminal decision, error is linear in p with nonnegative coefficients. Minimization over this common class of policies implies monotonicity, positive homogeneity and superadditivity. In particular if a vector dominates a sum of vectors componentwise, its optimal error is at least the sum of their individual optimal errors. The last statement follows by applying the same policy to every summand before minimizing. No assumption of equal normalized posteriors enters.

Let r(s,o) be the four integer likelihoods in eighths for setting s and outcome o. Write ⊙ for coordinatewise multiplication. Conditioning on the first observation gives

    V_0(p) = sum(p) − max(p)
    V_h(p) = min_s Σ_o V_(h−1)(p ⊙ r(s,o)) / 8.

The following seven rows are simultaneous induction hypotheses. The label D in this table denotes a mass vector, distinct from the fourth physical hypothesis. With δ = 2^(-h), the assertion on each row is V_h(p) ≥ δ(a + bδ).

| Label | p | a | b |
|---|---|---:|---:|
| O | (1,1,1,1) | 4 | −1 |
| K | (0,1,2,1) | 3 | −1 |
| B | (2,1,2,1) | 4 | 0 |
| T | (2,1,2,2) | 5 | 0 |
| R | (1,1,0,0) | 1 | 0 |
| S | (0,0,1,1) | 1 | 0 |
| D | (0,1,0,1) | 0 | 1 |

At h = 0 each row satisfies sum(p) − max(p) ≥ a+b. For h ≥ 1 write t = 2^(1−h). Given a row and setting, choose one string of labels per outcome. Require that the summed mass vectors in that string are dominated componentwise by p ⊙ r(s,o). Empty strings contribute zero. Sum the coefficients of all labels across those eight strings to obtain A and B′. It suffices that

    A ≥ 4a,     A+B′ ≥ 4a+2b.

Indeed these inequalities at t = 0,1 imply A+B′t ≥ 4a+2bt by affine interpolation. Superadditivity, the induction hypothesis and the Bellman recursion bound this action's error from below by t(A+B′t)/8 ≥ δ(a+bδ). The bound holds for every action and hence for the minimizing action.

## Finite certificate

[All 56 decompositions](horizons.json) are given in lexicographic outcome order 000,001,…,111 using the three representative sites in that order. The integer rows in [decision.py](decision.py) determine the products. For instance, for O and XZZ the eight strings are

    RROO, empty, empty, SS, SS, empty, empty, SS.

The first outcome has masses (8,4,2,2) and dominates 2R + 2O = (4,4,2,2). Each SS equals (0,0,2,2). The unused 110 outcome identifies L exactly. Summing yields A = 16 and B′ = −2, tight at both endpoints. For the other choices the [checker](horizons.py) tests the same coordinate inequalities, both endpoint inequalities and the base cases using integers. Its search chooses a packing recursively. Only the displayed inequalities are needed, regardless of how the certificate was found.

Run `python -m core.horizons | diff core/horizons.json -` at the repository root. The proof uses a finite certificate and a mathematical induction. The Lean four-shot computation is separate. This all-horizon argument has not been formalized in Lean.

## Attainment

The row O gives V_h(O) ≥ 4δ−δ². Under the stated policy P is always identified. L contributes δ for an all-zero run. Both C and D contribute δ² apiece for an all-zero run. If the cat pair is identified at shot j, only D can be mistaken, with remaining even-parity probability 2^(j−h). Its additional error is

    Σ[j=1..h] 4^(1−j) (3/4) 2^(j−h) = 3δ(1−δ).

The total is 4δ−δ². Divide by four to normalize the prior. The formula includes h = 0 with decision P. It establishes an exact finite-horizon result for the ideal causal experiment, independent of the separate asymptotic fixed-schedule comparison.

## Exact fixed designs at every horizon

Fix k copies in setting XXX and m = h−k in other settings. Put y = 2^(−k), z = 2^(−m) and u = yz. The **minimum unnormalized fixed error** is

    F(k) = y + u + z² + (1−y) min(u,z²).

Divide by four for the uniform prior. It is attained with m copies of XZZ and k copies of XXX followed by the maximum-likelihood decision. This decision uses all four likelihoods, including on histories where the XZZ outcomes are all zero.

**Proof.** Write P,L,C,D for the four likelihoods of a particular complete outcome string. The unnormalized error sums these three terms over strings:

    min(P,L) + min(C,D) + min(max(P,L),max(C,D)).

The second sum is y because the all-X outcomes under C impose k independent even-parity constraints on the D law. The first sum is at least u. The third is at least the L,D overlap, hence at least z². The missing term is at most min(u,z²), so either doubling the first or the third lower bound suffices.

1. For each reduced setting P and L are uniform on nested supports with size ratio two. On ZXX and ZXZ the smaller support belongs to L, and on the other six it belongs to P. If b shots use the former settings, the first sum is exactly 2^(−max(b,h−b)) by multiplying support sizes and taking the lesser constant density on the intersection. This is at least 2u if both orientations occur. If k = 0 the missing term vanishes. For k > 0, XXX supplies the P-smaller orientation. Thus only b = 0 remains.
2. Any non-XXX shot outside XZZ and ZZZ in the remaining menu gives one-shot L,D overlap 1/2, doubling the z² product bound. If a > 0 shots use XZZ and b′ > 0 use ZZZ, their only common L,D outcome per shot is 000. The L,D probabilities there are (1/2,1/4) on XZZ and (1/4,1/2) on ZZZ. Their product overlap is z² times min(2^a,2^b′), again enough.
3. For pure XZZ or pure ZZZ on the m other shots, only the all-zero outcome on these shots contributes to the third sum. On the k XXX shots take the D law as reference. Let E denote all first bits zero, and H all parities even. Under D these events are independent, each of probability y. Relative to D, the four likelihood multipliers for these k shots are (1_E/y,1,1_H/y,1).
4. With XZZ the other shots contribute masses (1,z,z²,z²) at all zeros. On E the third sum receives y z²(2−y), since P dominates both cat likelihoods. On the complement of E it receives (1−y)² z² + (1−y) min(u,z²). Adding gives exactly the desired third term z² + (1−y) min(u,z²). Both pair bounds are attained.
5. With ZZZ those masses are (z,z²,z,z). The third contribution is y z(2−y) + (1−y)z². Subtracting z² leaves yz(2−y−z), at least (1−y)u. This completes the fixed-design proof.

**Optimal count.** Use k = floor(2h/3). This count is unique except for h = 3 where k = 1 and k = 2 tie. Here is a direct check. Write w = z². For k ≤ h/2 the objective is y + u + 2w − yw. For k ≥ h/2 it is y + 2u + w − yu. Moving from k to k+1 halves y and quadruples w.

* If both counts are in the lower region the change is −y/2 + 6w − yw, strictly negative since y/w = 2^(2h−3k) ≥ 16.
* If both are in the upper region the change is −y(1−u)/2 + 3w. For h ≥ 3 this is negative exactly when 2h−3k ≥ 3, since 4 < 6/(1−u) < 8. At h = 2 the upper-region move from 1 to 2 increases the objective.
* The odd-horizon crossing from (h−1)/2 to (h+1)/2 changes the objective by −y/2 + 2u. It is positive at h = 1, zero at h = 3 and negative thereafter. At h = 0 only k = 0 is admissible.

These comparisons give the stated minimizer. The nearest-integer construction in the exponent argument remains sufficient for that asymptotic result. Exact fixed optimization uses the floor and the full likelihood decision.

The [integer replay](fixed.py) evaluates every one of the 12,870 schedule multisets through eight shots including the empty design. It checks attainment separately at each k and checks minimizers of the formula through h = 100. The proofs above cover arbitrary h and remain outside Lean.
