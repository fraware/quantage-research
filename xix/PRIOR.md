# What survives conditional measurement error?

This mathematical audit treats a single, unknown, fixed label and fresh observations. It assumes a nonempty finite menu of settings available after every history and a finite alphabet of complete detector words. A policy chooses a setting before each observation. The positive prior π need not be uniform. Delete zero-prior labels when discussing average error. A fixed sequence is a special case. No hardware evidence is assumed.

## Relevant precedents

* [Nitinawarat, Atia and Veeravalli](https://arxiv.org/abs/1205.0858) establish a strict causal advantage in a multihypothesis example and distinguish binary from multihypothesis error exponents.
* [Brandão, Harrow, Lee and Peres](https://arxiv.org/abs/1308.6702) study binary testing when a distribution from each convex family is chosen adaptively. This is a close precedent for the pairwise tests below.
* [Charalambous et al.](https://arxiv.org/abs/1301.4763) study optimization of linear functionals under total variation constraints. [Iyengar](https://doi.org/10.1287/moor.1040.0129) develops robust dynamic programming under rectangular uncertainty.
* [Bovy et al.](https://ijcai.org/proceedings/2024/740) show why the information available to nature and the persistence of parameter choices matter in partially observable robust control.

These precedents preclude claiming novelty for adaptive sensing, the local mass transfer rule or rectangular robust recursion. The application below isolates a boundary for the specific preparation family. No priority claim.

## Exact policy evaluation and bounds

For label i and action a let pᵢₐ be the nominal row. Nature selects a conditional row q after learning the label, public history and action. Require TV(q,pᵢₐ) = ½ Σ |q−pᵢₐ| ≤ εᵢₐ. Choices at different labels and histories are unrestricted by each other. Each row allows arbitrary correlations within a shot subject to its radius. History dependence permits bounded drift. Persistent shared calibration parameters generally give a smaller model.

For a prescribed deterministic tree, at a leaf with declaration j write vᵢ = 1[i≠j]. At a node using a compute

    vᵢ = max_q Σ_o q(o) vᵢ(child o).

The maximum is exact by backward induction. Nature realizes each optimal continuation separately and then chooses the current row. Move nominal probability from the smallest child costs to a maximal cost, stopping at the radius or when all mass sits on maximizers. For any moved amount the gain per unit is at most the maximum minus the donor value. Removing the cheapest mass first attains the largest such gain, proving the rule. Include all outcomes, even those impossible under every nominal row. The total worst risk equals Σ πᵢ vᵢ.

The minimum nominal risk over a class lower-bounds the optimal robust risk in that class. Any complete tree in the class evaluated as above gives an upper bound. A strict gap between the causal upper and fixed lower certifies a robust advantage. Overlapping bounds leave the comparison open. Worst risk of a nominal optimum alone does not establish robust optimality.

For an exact deterministic search start with all declaration vectors. For each action select one continuation vector per outcome, applying the backup componentwise. Union across actions and remove componentwise dominated vectors. This finite recursion is exact by tree decomposition and monotonicity. Minimize the prior dot product only at the root. A fixed schedule constrains actions uniformly across nodes of the same depth. Different labels must share each decision, and nominal posterior pruning is insufficient. Mixed policies with private randomization require separate analysis.

## A necessary and sufficient condition for robust consistency

Define dᵢⱼ = maxₐ [TV(pᵢₐ,pⱼₐ) − εᵢₐ − εⱼₐ]. Worst average error tends to zero with growing budget exactly when every distinct positive-prior pair has dᵢⱼ > 0.

**Necessity.** If dᵢⱼ ≤ 0, for every setting the two balls meet on the segment between their centers. Nature uses the common row for both labels. The entire transcript, including actions, has identical law by induction even for randomized procedures independent of the truth. Error is at least min(πᵢ,πⱼ). Add these bounds for disjoint pairs, since nature chooses their rows separately.

**Sufficiency.** For each pair choose an action attaining the maximum and the event E where its i row strictly exceeds its j row. Nominal event probabilities differ by TV. The conditional mean of its indicator under i is at least pᵢₐ(E)−εᵢₐ and under j at most pⱼₐ(E)+εⱼₐ. Use their midpoint to classify with m repetitions per selected setting. Each side errs with probability at most exp(−m dᵢⱼ²/2). Indeed the centered conditional Bernoulli log moment generating function has value and derivative zero at zero and second derivative at most 1/4, the variance under exponential tilting. Iteration bounds the centered sum's log moment generating function by mλ²/8. Apply Markov at λ = ±2dᵢⱼ for a deviation m dᵢⱼ/2. Reuse shots across tests with the same setting. Declare the label winning every pair involving it, breaking cycles arbitrarily. A union bound over the true label's opponents proves convergence. Fixed schedules suffice for consistency. Finite error and exponents can still favor adaptation.

## Exact boundary for the ideal four-state rows

Use the [Phase XVIII definitions](../core/ADAPTIVE.md) and a common conditional radius ε. XZZ gives P point mass at 000, L equally on 000 and 110, and C,D uniform on 000,011,100,111. Thus P versus L has TV 1/2 and each cross pair between {P,L} and {C,D} has TV 3/4. XXX distinguishes C from D by the even parity event with TV 1/2. Across all eight actions P,L always have TV 1/2 and C,D never exceed 1/2 by the [overlap table](../core/ADAPTIVE.md#lower-bounds). Hence both the full menu and the two-action menu have the following boundaries.

* For ε < 1/4 use m copies of each action. The union bound gives error at most min(1, 3 exp(−m(1/2−2ε)²/2)).
* For 1/4 ≤ ε < 3/8 the exact limiting optimal error is min(π_P,π_L)+min(π_C,π_D), equal to 1/2 under equal priors. Simultaneous disjoint pair collapse proves the lower bound. On XZZ the event {000,110} has probability one in the first group and 1/4 in the second. Its conditional gap is at least 3/4−2ε. Test the group with the same midpoint rule and declare its higher-prior member. This attains the lower bound up to an exponentially vanishing group error.
* For ε ≥ 3/8 the pair lower bound persists. The next section treats a separate randomized uniform-prior problem. Without XXX, C and D already coincide at zero radius.

These are mathematical statements about the specified row balls. A restricted physical noise model need not realize their least favorable rows. A calibration average does not bound conditional errors at every history. A reduction that discards detector bits needs a new justification if actual noise conveys label information in them. Neither a hardware noise threshold nor a Lean certificate follows from this argument.

## Completion for uniform priors with a private terminal coin

Here the procedure may draw a fresh private random declaration after the observations. Nature cannot condition on that coin. This enlarges the deterministic class. For either menu the limiting minimax average error is **5/8 for 3/8 ≤ ε < 5/12** and **3/4 for ε ≥ 5/12**. The first interval is specific to the stated randomized analysis. The second also holds for deterministic policies.

For each setting other than XZZ all four balls already intersect at radius 3/8. The following explicit centers use [the nominal rows](../core/decision.py). A midpoint is the average of two rows, and the last column gives the minimum overlap Σ min(center,row) over the four rows by direct substitution.

| Setting | Center | Minimum overlap |
|---|---|---:|
| XXX | midpoint P,C | 3/4 |
| XXZ, XZX | midpoint P,D | 5/8 |
| ZXX | midpoint L,D | 3/4 |
| ZXZ | midpoint L,D | 5/8 |
| ZZX | midpoint P,D | 3/4 |
| ZZZ | masses (3,1,2,2)/8 on (000,010,100,111) | 5/8 |

At XZZ each of the sets {P,L}, {P,C,D}, {L,C,D} has a common row at radius 3/8 by taking midpoints of the distinct rows in that set. Write sᵢ for the infimum success probability conditional on i. Identical transcript laws within each set imply

    s_P+s_L ≤ 1,   s_P+s_C+s_D ≤ 1,   s_L+s_C+s_D ≤ 1.

The three constraints use different admissible nature strategies. Since nature can condition on the true label, worst average success equals the average of the four infima. Adding the inequalities gives total success at most 3/2 before dividing by four.

To attain the bound asymptotically repeat XZZ. For any ε < r < 5/12 retain labels within TV distance r of the empirical row. All three distinct nominal rows cannot survive. Indeed a common row q would need q(000) ≥ 1−r and q(110) ≥ 1/2−r from P and L, while q({000,110}) ≤ 1/4+r from C or D. These imply r ≥ 5/12. Give each surviving P or L probability 1/2 and each surviving C or D probability 1/4, assigning any leftover arbitrarily. This fits because C and D survive together or neither does. The true label survives with probability tending uniformly to one. The average conditional row is within ε by convexity, and the empirical frequencies converge to that average in probability by the preceding conditional tail bound applied to each word and both signs. The guaranteed success probabilities sum to 3/2 in the limit.

At radius 5/12 a common XZZ row has masses (7,1,2,2)/12 on (000,110,011,100). All four labels then permit identical transcripts for every policy. A constant guess attains the optimal uniform-prior success 1/4.
