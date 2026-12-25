# Worst-case adaptive identification for one or two active sites

## Result and scope

Let T(n)=n(n+1)/2 and K=ceil(log₂ T(n)). A support is a singleton or an unordered pair of distinct labelled sites. A binary preparation Q returns one if the support is contained in Q. Every subset is available. The target is deterministic zero-error agreement of two promised functions using identical paired questions. One paired question costs two calls. Noise, readout implementation costs, unrestricted functions, unpaired queries and source access are separate models.

Write D(n) for the minimal worst-case number of paired questions. We obtain

* K ≤ D(n) ≤ K+1 at every positive width. A finite recurrence below decides which, with exponential worst-case search.
* D(2^m−1)=2m for m≥3. D(2^m)=2m for m≥0. Both possible differences from K occur infinitely often.
* D(n) is the first h with U(h) ≥ n through n=2044, using the capacity recurrence below. The first open cases for these constructive bounds are 2045 and 2046. No general sufficiency theorem for U is assumed.

[Chang, Hwang and Lin (1982)](https://doi.org/10.1016/0166-218X%2882%2990067-1) discuss minimax group testing for two defectives. A [recent preprint](https://projectdiderot.com/papers/7fd2acd5-61d7-421c-ac2f-707b90314980) reports much larger finite ranges for exactly two defectives. Our singleton corresponds to an edge to an extra dummy vertex. Complementing Q turns containment into a negative group test, but the dummy must always be excluded from this test. Allowing tests containing the dummy can reveal information about singleton status unavailable here. We have not established equivalence of the optima or priority of these results.

## Reduction to identification

Restrict any correct comparison policy to equal responses. If two different supports survive at an accepting leaf, using one on each side produces the same transcript and a false acceptance. Therefore an equal path identifies one support. Conversely use an identification tree, stopping at the first discrepancy. If answers continue to match, both supports follow the same path to a unique leaf. This also proves why evaluating each equal path suffices. Source-based checks in [STRUCTURE.md](STRUCTURE.md) can use information unavailable in this model.

## Capacity

An identification tree of depth h has at most 2^h leaves. In a full problem of width n, a question with s ones leaves the full problem on s sites after a yes and T(n)−T(s) other possibilities after a no. Thus with U(0)=1,

    U(h+1) = max { n ≥ 0 | T(n) ≤ T(U(h)) + 2^h }.

Induction gives n≤U(h) whenever D(n)≤h. We discard potentially useful constraints on the no branch. The recurrence alone only proves necessity.

[Lean](../formal/Adaptive.lean) encodes the supports of a list as its upper triangular pairs with diagonal. A proof that filtering by an affirmative answer preserves the full subproblem connects the tree to the bound. Solves counts surviving list entries, so apply it to a list of distinct sites. Empty or early-terminal branches can be padded. The proof of the paired reduction above remains mathematical. Lean proves the step, instantiated bounds through depth 20 and the infinite obstruction for this identification representation.

For the obstruction, U(5)≤6. Put d=2m−1 and b=2^m−2. If U(d)≤b, two steps give T(U(d+2))≤T(b)+3·2^d. The latter is strictly less than T(2b+3), with difference b/2. Hence U(d+2)≤2b+2. Induction excludes width 2^m−1 at depth 2m−1. Searching minimum then maximum independently gives depth 2m. At width 2^m the counting bound already requires 2m.

## Universal constructions

Order the sites. For minimum i (zero-based), the maximum has n−i choices including i. Reserve a dyadic block of length 2^ceil(log₂(n−i)) for that minimum. Put W(n) equal to the sum of these lengths. The lengths are nonincreasing, so every block starts on a multiple of its length. Put them consecutively in a power-of-two interval of length 2^H with H=ceil(log₂ W(n)). A binary cut between blocks tests whether the minimum lies in a suffix by asking containment in that suffix. Skip empty branches. Once the minimum is known, binary search for the maximum by containment in prefixes. This takes at most H questions. Conversely any policy determining the minimum first using only questions about the minimum needs that much worst-case capacity, by summing the required dyadic subtree sizes. The restriction to minimum-only questions is essential.

For p the largest power of two ≤n, W(n)=(2p²+1)/3+2p(n−p) by summing dyadic groups. Each summand defining W is at most twice its unrounded value. Thus W≤2T and H≤K+1. [general.identify](general.py) inverts this formula using integers without allocating a register. It takes an inclusive interval oracle.

For an arbitrary feasible seed of width w at depth h, partition up to w·2^b sites into blocks of size 2^b, padding inactive sites. Ask the seed questions on entire blocks. Two distinct blocks require at most b further questions each, including the other block when localizing a site. One occupied block requires at most 2b questions by the interval construction. Thus D(w·2^b)≤h+2b. [lift.locate](lift.py) takes an oracle for a tuple of half-open intervals. Its seed construction costs real CPU and memory. This bound is on observations only.

## Exact decision and finite upper witnesses

For the residual family F use loops for singletons and edges for pairs. Feasibility at depth h is true if |F|≤1 and false if |F|>2^h. Otherwise it holds exactly when some Q induces a proper nonempty subfamily F[Q] such that F[Q] and F minus F[Q] are both feasible at depth h−1. This follows by cutting or grafting the root. The test at K suffices. In [general.exact](general.py), equal adjacency rows are grouped. A swap within one group preserves all edges and loops, so trying each selected multiplicity per group covers every question up to symmetry. Split groups into selected and unselected parts, retain the corresponding edges for each answer, then merge equal rows again. SearchLimit, recursion limits and memory exhaustion give no verdict. The unrestricted mathematical recursion terminates on finite states.

For positive witnesses [twins.py](twins.py) accelerates search by splitting at most two groups partially. It uses no failure of this heuristic as an exclusion. The verifier rebuilds groups from concrete labelled surviving pairs, splits them by direct containment, requires nonempty children, checks every leaf and hashes the concrete questions and labels in order. A successful tree at a given width covers every smaller width by restriction. The [witness log](../runs/20261223-phase-v/trees.json) is a deterministic replay digest, not a standalone Lean certificate.

| Depth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum width | 1 | 1 | 2 | 3 | 4 | 6 | 9 | 14 | 21 | 30 | 43 |

| Depth | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum width | 62 | 88 | 126 | 179 | 254 | 360 | 510 | 722 | 1022 | 1446 |

At depth 21 doubling the 1022-site seed covers 2044. Depth 20 excludes all widths above 1446. More generally the achievable width at depth h≥19 is at least 1022·2^((h−19)/2) for odd h and 1446·2^((h−20)/2) for even h. These are at least 511/512 of the continuous counting ceiling 2^((h+1)/2). This ratio compares widths. It is neither a success probability nor a proof that every U(h) is attained.

## Fixed tests

[FixedColumns.lean](../formal/FixedColumns.lean) proves safe pruning of the search over sublists. A column records the tests on which its site is zero. Miss signatures are unions. For two or more sites no column can be empty, since adding it to another singleton would be invisible. Including the empty signature is therefore harmless. Sorting distinct columns amounts to permuting sites. The kernel checks the full four-row and five-row exclusions and seven reduced six-row cases.

To justify the latter reduction for eight sites, each column is contained in eight distinct signatures including its own, so it has at most three ones in six rows. A column of weight one would force every other column to avoid that point by incomparability. The other seven would fit in five rows, contradicting the six-column exclusion by restriction. Take the two lightest columns, weights (2,2), (2,3) or (3,3). By incomparability their intersection is smaller than the first weight. Relabel rows to put shared points first, then those of the first column alone, then those of the second alone. The seven possibilities give the seven initial masks. Remaining columns must weigh at least as much as the second, and pass distinctness with the first two. Lean generates these domains and checks that no six further columns complete them. This symmetry reduction and the reduction to sorted columns are written arguments. The seven-row obstruction for ten sites remains a Python result.

## Reproduce

From the repository root with CPython 3.12 and the pinned Lean toolchain, run the following. All generation is deterministic.

    python -m unittest discover -s phase5
    python -m phase5.twins
    python -m phase5.review
    lake env lean -DwarningAsError=true formal/Adaptive.lean
    lake env lean -DwarningAsError=true formal/FixedColumns.lean

See the [cycle journal](../runs/20261223-phase-v/summary.md) and [independent evaluation plan](TRIAL.md).
