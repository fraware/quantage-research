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
