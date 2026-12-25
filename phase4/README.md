# Identification from prepared binary inputs

A support S is a nonempty subset of n labelled sites. Its response is the product of those bits. A preparation with zeros on Z misses S iff Z intersects S. Use all labelled binary preparations, with exact deterministic answers unless specified. These are mathematical experiments. Any physical application needs a separate demonstration of state preparation, labelling and error bounds.

## Restricted orders

Write L(n,d) for the least number of fixed binary rows distinguishing every support of size at most d, including singletons. A column is the set of rows where its site is zero. Miss signatures are unions of columns. For any specified subfamily F the counting bound is ceil(log₂ |F|), and n singleton zero masks suffice. The following recurrence uses the full downward family through order d, with 2 ≤ d < n.

    L(n,d) ≥ min(1 + L(n−1,d), d + L(n−1,d−1)).

If a point (row) belongs to a single column, remove both. All remaining unions have the same value at that point. Otherwise every column has weight at least d. An empty column makes adding its site invisible to a different singleton. For positive weight below d, choose one other column per point. Their union already covers the column, so adjoining it gives a collision. Now remove any column and every row in it. A collision of residual unions through order d−1 would persist after adjoining the removed column to both. This proves the bound. Restriction also gives monotonicity in n and d. Singleton identification needs ceil(log₂ n) rows. For d=n, comparing the full set with each one-site deletion forces every singleton zero mask for n≥2.

[Computation](higher.py) combines these inequalities with the [pair exclusions](../phase3/pair_certificate.py). The [table](../runs/20261223-phase-iv/higher.json) lists lower bounds for d=1 through min(n,6). Every 3 ≤ d ≤ n ≤ 12 requires exactly n rows, by monotonicity and the singleton construction. The final step for (12,3) follows below. Neither these finite exclusions nor the recurrence have been certified in Lean.

### Twelve sites through triples

Suppose 11 rows suffice (pad if needed). The recurrence gives L(11,3) ≥ 11, ruling out private rows. Removing any column must leave eight rows by L(11,2)=8. Thus all twelve columns are triples. Two cannot share two points, since the remaining point is covered by another column and two columns would cover a third. The maximum row degree is at least four by averaging 36/11, and at most five since triples through one point use disjoint pairs among ten leaves.

The executable check fixes the maximum-degree point and labels its incident triples as consecutive pairs plus that point. Remaining triples avoid the point. Recursion adds them in increasing order and discards intersections larger than one, permanent union collisions and branches with insufficient remaining choices. No branch completes. Node counts depend on this pruning.

A second argument dispenses with this last search. Call the incident triples spokes and the other triples extras. For spokes A,B with leaves a,a′ and b,b′, extras meeting both use at most two of the four possible leaf pairs. Repetition violates linearity. Opposite corners together cover all four leaves, making adjoining A or B indistinguishable. Further, if E={a,b,c} meets a third spoke C, its pair A,B is exclusive. A second extra F meeting both must share a corner coordinate, say F={a,b′,z}. Then C∪E∪F=C∪B∪F. This applies to each of the three pairs met by E.

At degree five all seven extras meet three spokes, demanding 21 exclusive pairs among ten. At degree four let X,Y be the two unmatched points. Let u,v,w count extras with zero, one and two unmatched points respectively. Then u+v+w=8, w≤1, v+2w≤8 by maximality, and 6u+v≤12 by pair capacity. The only possibilities are (0,8,0) and (1,6,1).

In the first case four triples through X pair up all eight leaves. Given E={a,b,X}, the X-triple F through a′ makes E∪B∪F=A∪B∪F. In the second case let G contain X,Y. Two one-unmatched extras meeting the same spoke pair must share a leaf, say E={a,b,X}, F={a,b′,Y} up to relabelling. But E∪B∪G=F∪B∪G. Only three pairs remain after the three-spoke extra, insufficient for six extras. This proof still uses the earlier pair bounds.

## Multiple integer histograms

For all nonempty supports, n≥2 and k fixed positive integer histograms of masses M_j, injectivity implies

    ∏(M_j+1) ≥ 2^n,     ∑ M_j ≥ k(2^(n/k)−1).

Indeed every nonempty support has nonzero miss count somewhere. Otherwise adjoining it to the complement of one of its elements gives a collision. Thus the empty support can be included for counting. Apply arithmetic–geometric mean. In particular max M_j ≥ ceil(2^(n/k))−1. For 1≤k≤n, split sites into balanced blocks and give the single-zero rows in each block weights 1,2,4,... . Each miss count is the local support mask. If k divides n both mass bounds are attained. For unequal blocks we claim an upper bound only. [Exact decoder](blocks.py) uses normalized means and requires radius strictly below half the inverse largest block mass. This spacing is attained by toggling the lowest bit in a largest block while another bit stays set.

At b fractional bits including endpoints the output alphabet alone requires (2^b+1)^k ≥ 2^n−1. A fixed binary design correcting e arbitrary flipped row answers needs pairwise Hamming distance at least 2e+1 by disjoint error balls. Full support versus each deletion therefore forces 2e+1 copies of each singleton zero mask. Repetition and majority achieve this for all orders. For independent sampling, simultaneous confidence, density and rounding see [finite precision](NOISE.md). Different error models have different budgets.

## Proof scope and experiments

[HistogramMass](../formal/HistogramMass.lean) treats integer multiplicities as repeated shots. Each Boolean miss function preserves empty and binary unions. The theorem proves the one-histogram lower bound under injectivity, without assuming independent shots. [SearchCertificate](../formal/SearchCertificate.lean) verifies exhaustive negative certificates by recomputing every child. Supply a finite row domain, a Boolean acceptance predicate and a reduction proof for each excluded length, plus a positive witness. Soundness is relative to that domain and predicate. The concrete instance checks all 1+8+64 sequences shorter than three and one three-row witness for singleton/pair targets on three sites. No external solver or trusted pruning. Exponential reduction cost limits this approach.

[Adaptive engine](adaptive.py) receives only two callable oracles. While replies agree it maintains all compatible singleton/pair conjunctions, minimizing the larger surviving class at each step. This is greedy, with up to 2^n possible queries scored per step, n≤12. The verifier recomputes compatibility directly. Conditional agreement follows because each promised function must be the sole survivor. Establish both memberships independently, e.g. by verified constructors. A promise flag cannot prove this. Without a promise an unseen input can always be changed. Direct disagreements establish numerical difference only. [Replay and limitations](../runs/20261223-phase-iv/summary.md).

## Prospective competition

Extend [custody intake](../phase3/CUSTODY.md) by setting manifest.protocol to competition.commitment(protocol_bytes, caps) before freezing the manifest. Each review adds calls. Use competition.evaluate to check both arms against the same per-case human_ms, cpu_ms and calls ceilings. Missing evidence and overruns invalidate the comparison and stay in the ledger. complete_within_caps checks records only.

The external custodian must lock system and dependency digests, meter setup, failed runs, validation and repairs, verify qualifications on disjoint tasks and select previously unseen transitions without disclosing fixes. Use native Pasqal tools, tests, structural checks and deterministic construction in both arms. Add frozen probes only in the assisted arm. Randomize qualified reviewers across independent batches with no repeated exposure to the same transition or related fixes. Keep sealed pre-change contracts, reference answers and blind repair judgments with distinct people. Include preserved behavior and ambiguous changes. Freeze sample size, stopping rule, case clustering and budgets before opening. Report paired differences by transition with uncertainty clustered by project and reviewer where supported. A single reviewer pair confounds tool and reviewer effects. No external trial has run.

## Optimal adaptive depth through twelve sites

This additional analysis was performed after calibration. Each question probes both deterministic oracles at the same input. Under the singleton/pair promise, the minimum worst-case number of such questions for exact agreement is also the identification depth. On an equal transcript every support compatible with one side is compatible with both. If two survive, a different pair can mimic the equal transcript, so an exact strategy must isolate one support. Conversely use an identification tree until disagreement or a unique survivor. This concerns deterministic zero-error paired questions only.

Let T(n)=n(n+1)/2. A depth-h tree has at most 2^h equal-answer paths. A question with m ones leaves all T(m) supports on those sites after a positive answer, and T(n)−T(m) after a negative answer. Thus a depth is impossible if capacity fails or every m either overflows the negative child or has an impossible positive child of depth h−1. This one-sided recursion is a lower bound. It need not decide feasibility in general.

For example, at five sites depth four demands a triangular number between seven and eight. At seven sites depth five forces a five-site positive child. At ten sites depth six forces a seven-site positive child. These three obstructions close the gaps left by counting. [Replay](depth.py) independently checks the surviving support on every equal path of the frozen strategy. A differing pair follows the left support's equal path up to its first disagreement, which must occur by that path's end. Hence the equal paths also bound all unequal runs.

| Sites | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Optimal paired questions | 0 | 2 | 3 | 4 | 5 | 5 | 6 | 6 | 6 | 7 | 7 | 7 |

Each question costs two calls. The [path distribution](../runs/20261223-phase-iv/depth.json) is a finite software check with a written reduction. It carries no guarantee about average cost for a new population or about semantic intent.
