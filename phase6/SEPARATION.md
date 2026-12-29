# A strict separation after an admissible transcript

## The two models

Write D(n) for the minimax depth for a singleton or a pair on n sites and E(N) for the classical minimax depth for exactly two distinct defectives on N labels. Use binary deterministic tests and zero error. Add one label d. Replace a singleton i by {i,d} and keep every pair. A containment question Q becomes containment in Q∪{d}, or equivalently the negation of the OR test on its complement. Thus D(n) is **exactly** the classical optimum on n+1 labels when a designated label may never enter an OR test. The correspondence preserves the whole decision tree, including every individual path length.

Consequently E(n+1) ≤ D(n) ≤ E(n+1)+1. The second inequality follows from the [ordered construction](../phase5/README.md) and counting since both problems have T(n)=n(n+1)/2 hypotheses. A common upper bound on the width at depth h is U(h) for our problem and U(h)+1 for the classical problem. Indeed the classical negative OR branch on m untested labels leaves all pairs on those m labels. Even for m=0 or 1 its size is bounded by T(U(h−1)). The other branch has capacity 2^(h−1). This gives the same recurrence. Wherever a restricted tree meets the shifted classical lower bound on depth, the two full problems have identical minimax depth. This deduction uses no external certificate.

## Structure of the residual games

Intersect all affirmative containment sets to get the remaining universe W. Each negative answer deletes every singleton and pair inside the tested subset of W. Thus the surviving singleton sites A are joined to all other sites. The remaining sites carry a graph of surviving pairs. Conversely any such residual family with at least one hypothesis can be obtained by first restricting to W and then asking for negative answers on each missing singleton and each missing pair outside A. All retained hypotheses give exactly these answers. In the classical encoding the dummy is adjacent precisely to A.

For the special residual after a single negative answer, A is a clique and the complementary group including d is independent, with every cross-edge present. Every *first split size* available classically is also available under the restriction. If a containment question selects a member of the independent group, relabel that member as d. If it selects only k clique vertices with k>0, replace one of them by d. The affirmative child remains a complete graph on k vertices. For k=0 select d alone. The complementary child can change. Thus a first-level split-size argument cannot by itself distinguish these special residuals.

## Counterexample to unrestricted transfer at general residuals

Take ten real sites A={0,1}, B={2,3,4,5}, C={6,7,8,9}. For each of the 16 pairs (b,c) in B×C ask containment in {b,c} and receive no. The common transcript is feasible, for example on singleton 0. Its survivors are the two singletons in A, the pair in A, the 16 pairs from A to B or C, and the 12 internal pairs of B and C. There are 31 hypotheses. The classical transcript uses containment in {b,c,10} each time.

A restricted question selecting x,y,z real sites from A,B,C has affirmative branch size

    T(x) + x(y+z) + y(y−1)/2 + z(z−1)/2.

For x=0 the maximum is 12. For x=1 the size is 1 plus two members of {0,1,3,6,10}. For x=2 the size is 3 plus two members of {0,2,5,9,14}. Neither 15 nor 16 occurs. A depth-five tree on 31 hypotheses would require a 15–16 split, so the restricted depth is at least six. A restricted depth-six witness is provided.

With unrestricted classical tests, containment in {0,1,2,3,4,6,7} **without** label 10 gives a 15–16 split. The supplied tree finishes in five questions. Counting gives a matching lower bound. Therefore **the same 31 hypotheses require exactly five classical and six restricted questions**. This disproves a general residual-by-residual transfer lemma. The transcript uses sixteen questions and does not have to appear in an optimal tree from a full register. The example neither disproves the full-register recurrence nor establishes a gap for the initial problem.

## Reproduction and scope

The search explored small graphs of interchangeable site classes, then a separate labelled search found the displayed certificates. The result requires only the [two mask lists](separation.py) and the split argument. Each list gives the internal masks in preorder, affirmative child first. A leaf has one survivor and consumes no mask. The verifier partitions labelled edges directly. Run from the repository root with standard Python.

    python -m phase6.separation
    python -m unittest phase6.test_separation

The classical minimax setting was studied by [Chang, Hwang and Lin (1982)](https://doi.org/10.1016/0166-218X%2882%2990067-1). [Rao, Rao and Sinha (2006)](https://www.sciencedirect.com/science/article/pii/S0378375804002472) already gave an adaptive 2k-test bound for at most two defectives on 2^k sites. The [December 2026 preprint submitted by Igor Randulfe](https://projectdiderot.com/papers/7fd2acd5-61d7-421c-ac2f-707b90314980), sections 5.1–5.2, gives the shifted recurrence as equation (8), reports the classical thresholds through depth 32, and describes grouping interchangeable labels, favouring few split groups and checking outcome maps. The manuscript identifies itself as AI-authored and unreviewed. Those ideas and the power-of-two result are not claimed as original here. The concrete residual separation above was derived independently in this cycle. Priority has not been established.
