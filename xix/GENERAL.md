# The limiting decision problem with conditional drift

Fix finitely many labels, settings and outcomes, with known positive prior π. For each label i and setting a, let U(i,a) be a nonempty compact convex set of probability vectors. Nature knows the label, action and public history, and chooses any next conditional row in the set. Choices are unrestricted across nodes. The terminal declaration may use a private random draw. No common unknown parameter is imposed.

Call a nonempty label subset E confusable if for **each** setting a, the intersection of U(i,a) for i in E is nonempty. This gives a hypergraph, including singleton edges. Then the limiting optimal average error, for both causal and fixed schedules, is

    1 − max Σᵢ πᵢ sᵢ   subject to   sᵢ ≥ 0,   Σᵢ∈E sᵢ ≤ 1 for every edge E.

This extends the [specific thresholds](PRIOR.md) to arbitrary priors and action restrictions. The fractional packing description of adversarial classification is established in [Feige, Mansour and Schapire (2018)](https://proceedings.mlr.press/v83/feige18a.html). The argument here explains why this repeated conditional experiment reduces to that static decision problem. No priority claim.

**Converse.** For any policy let sᵢ be its infimum probability of correct declaration under i. For a confusable subset, choose a common row for each action. Induction on the history gives identical transcript laws under all its labels even for adaptive settings. Their success probabilities under this strategy sum to at most one. Taking individual infima preserves the inequality. The adversary can choose strategies separately under each label, giving the desired prior-weighted bound at every horizon.

**Achievability.** For each nonedge E there is a setting a with empty intersection. The continuous function max over i in E of TV distance to U(i,a) has a strictly positive minimum over the compact simplex. Choose η positive and smaller than every such selected minimum, or any positive η if no nonedge exists. Repeat each setting m times in a fixed order. Retain i if every empirical row lies within η of its corresponding set. The surviving labels are an edge or empty. Assign each survivor its packing probability sᵢ and distribute the remaining mass arbitrarily.

For the true label each average of the conditional rows belongs to its convex set, path by path. For any event the empirical frequency deviates from the corresponding average conditional probability by more than η on the upper side with probability at most exp(−2mη²), by the conditional indicator bound in [the audit](PRIOR.md). Total variation is the maximum one-sided deviation over events. With A settings and d possible words the failure probability is at most A 2^d exp(−2mη²), uniformly over strategies. The success shortfall from the packing optimum is bounded by the same quantity. Ignore excess shots. This proves the claimed limit without exchanging a limit and a minimax optimization.

**Certificates.** For equal-radius TV balls, an edge enters at the maximum over settings of its smallest enclosing TV radius. [The replay](limit.py) finds a center q and a dual distribution w over events B. Any candidate q has maximum distance at least

    Σ_B w(B) maxᵢ pᵢ(B) − max_word Σ_{B containing word} w(B).

This follows by averaging the defining event inequalities. Equality to the proposed radius is checked exactly, as are packing feasibility and equality to a covering objective. Event indices in [the certificates](limit.json) start at one in increasing cardinality and lexicographic order among nonempty subsets of words numbered 0–7. Edge labels 0,1,2,3 mean P,L,C,D. Cover weights use the unnormalized prior. Floating point only proposes solutions. Degenerate witnesses can vary by solver.

For the 4:2:1:1 prior with independent 10% replacement by D per copy and a 5% simultaneous flip of every output bit, the limiting minimax errors differ between the full and global-only menus. On [9/40,63/200) they are respectively 3/8 and 1/2. This example operates on three sites. No wider-register reduction is assumed after noise. These radii are conditional TV bounds around already perturbed rows.
