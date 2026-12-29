# A logarithmic width gap and the six-site transition

A question asks whether a nonempty support of size at most two is contained in the selected sites. In R(a,b), a sites carry loops (singletons) and all their pairs survive, including every pair with the other b sites. The latter have no internal edges or loops. Write T(a)=a(a+1)/2, F(a,b)=T(a)+ab. Empty families need no questions. Throughout, P=2^h is a leaf budget, with h a nonnegative integer.

We use the [Chang–Hwang theorem (1981)](https://doi.org/10.1137/0602005) that a complete rectangle of r × s unknown pairs can be solved in ⌈log₂(rs)⌉ questions. Their two disjoint sets each contain one defective, and taking complements converts their test to containment with the answer inverted. We also use the [protected plus-one construction](../phase7/DUMMY.md). We do not assume optimality for all bipartite graphs. These are written arguments. The accompanying Python checks instantiate them. No priority claim is made.

## Completion with a reserve

**For all a,b,h, the inequality F(a,b)+3ah ≤ P suffices for completion in h questions.** Thus it is a terminal criterion for any prefix node admitting such an envelope, by restriction. The clique size need not be bounded.

Induct on h. Stop at mass at most one, which covers h=0. Write B=P/2.

* If 4T(a) ≤ P, select all a clique sites and y=max(0,b−floor(B/a)) others. The negative child is a rectangle with a(b−y) ≤ B edges. For y=0 the affirmative child is a clique with T(a) ≤ B/2 targets, solvable by the plus-one construction. For y>0 its mass drops by a floor(B/a)>B−a, and the reserve drops by 3a. Its new potential is therefore below B, so induction applies.
* Otherwise select all b independent sites and x clique sites. Choose the largest x≤a satisfying T(x)+xb+3x(h−1)≤B. Zero qualifies. The affirmative child R(x,b) fits by construction. The negative child is R(a−x,b+x), because all selected sites lose their internal pairs and loops. The two potentials at h−1 sum to at most P−3a. If x=a the negative child is empty. Otherwise raising x by one costs at most a+b+3(h−1). By hypothesis, 3ah ≤ P−T(a)−ab < 3T(a)−ab, giving a+b+3(h−1) < a+3(a+1)/2−3 ≤ 3a. By maximality the affirmative potential exceeds B−3a, so the negative one fits B. Induct on both.

Let Wₕ be the largest n with T(n)≤P, Mₕ the true full-register width and Uₕ the [positive-branch ceiling](../phase6/CAPACITY.md). Then

    max(0,Wₕ−3h) ≤ Mₕ ≤ Uₕ ≤ Wₕ.

Indeed T(n+3h)≥T(n)+3nh. Apply the theorem to R(n,0). At each depth at most 3h widths below the counting ceiling can remain undecided by this argument. For arbitrary growing a the same proof solves R(a,b) whenever b is at least 3h sites below its counting maximum. The guarantee says nothing decisive about a saturated boundary. In particular it does not prove Mₕ=Uₕ.

## A three-row hook

Let H(3,s,t) be a rectangle on three rows and s≥1 columns with t extra leaves on one distinguished column. It fits every power-of-two budget P≥3s+t. Put S=P/4, an integer.

If s≤S, reserve four binary blocks of S leaves each, one for each ordinary row and one empty. In the first two questions identify a row by selecting appropriate rows and all columns. Extra leaves can be routed independently, as the distinguished column is always present. Allocate them to unused positions within the four blocks. Inside an ordinary block the targets are a row star and private edges at the distinguished column. Include the row and distinguished column to choose any subset containing their common edge, orienting each split toward that edge while live. The empty block contains only a star.

If s>S, select two rows and S columns including the distinguished column, without any extra leaves. Yes gives a rectangle of size 2S. On no, select the remaining row and the same S columns without leaves. Yes gives a star of size S. No leaves a disjoint rectangle of size 3(s−S) and a star of size t, totalling at most S. Use the rectangle theorem and assign the star edges to unused binary leaves. This is possible since the star uses disjoint vertices and every subset of its edges can be selected independently. Short rectangle paths may be extended with vacuous questions.

Write C(r,s,t) for a looped universal hub over an exterior rectangle of dimensions r−1,s−1 with t extra private leaves on the hub. Its mass is rs+t. The [row criterion](../phase7/COMPLETION.md) solves C(2,s,t) whenever its mass fits. If 5s+t≤P and 6s≤P, C(5,s,t) also fits. Select the hub, one of the four ordinary rows, every ordinary column and min(t,P/2−2s) private leaves. Yes is the two-row cone, no is a three-row hook with the hub as distinguished column. Both fit P/2 by the two inequalities.

## Exact classification of R(6,b)

Let h=⌈log₂(21+6b)⌉, so h≥5. Exactly h questions suffice except when 21+6b=2^h−1. In that case exactly h+1 are needed. Thus the exceptional b are (4^j−22)/6 for j≥3, starting at 7, 39, 167 and 679. The exceptional depths now have period two, compared with period four for [five sites](../phase7/COMPLETION.md).

**Exclusion.** An exception requires P≡4 modulo 6, hence h even. The affirmative count T(x)+xy must be B or B−1 where B=P/2. For x≤2 the maximum is 3+2b<B−1. At x=3 the count is divisible by three while B≡2 modulo three. At x=4 the count is 2 modulo four while B is divisible by four. At x=5 it is divisible by five while B is 2 or 3 modulo five. At x=6 it is 3 modulo six while B is 2 modulo six. This exhausts the possibilities. The plus-one bound supplies the upper witness.

**Construction.** Otherwise the total mass is at most P−2 as it is odd. Pad b to floor((P−23)/6). This equals (P−26)/6 for odd h and (P−28)/6 for even h. Select four clique sites A and y=P/8−3 independent sites Y. Write m=b−y, s=m+1 and D=P/4. We have y≥1, m≥0 and 6s≤D, since 6s equals D−2 for odd h and D−4 for even h. The yes child R(4,y) has B−2 targets and closes by the four-site theorem.

On no the two remaining looped sites u,v are universal. There are all pairs between A and the m unselected independent sites, and Y sees only u and v. The total is at most B. Select u, all A, all m sites and l=min(y,D−5s) sites from Y. Yes yields C(5,s,l), which fits D by the preceding lemma. No yields C(2,y−l+1,4+m+l) with hub v, ordinary row u and ordinary columns the unselected part of Y. If l=D−5s then yes uses D and no fits D. Otherwise l=y and no has 6+b≤D targets since P≥32. This completes the proof.

For these single-negative residuals the conclusion also holds in the unprotected classical encoding. Every classical first split size can be obtained with protection by [relabeling](../phase6/SEPARATION.md), and the displayed constructions are already protected. Thus this second infinite exceptional family is a counting obstruction, not a protected-label separation.

## Checks

From the repository root run python -m phase8.growth and python -m unittest phase8.test_growth. The checks cover finite instances and are separate from the symbolic proof. The code verifies the size constraints of the analytic constructions and invokes earlier finite tree replay on small positive cases.

## Comparison with classical testing

[Deppe and Lebedev (2013)](https://doi.org/10.1134/S0032946013040078) give a classical guarantee of floor(2^((h+1)/2) − h 2^(h/4)) labels. Our construction on n real sites gives an unrestricted classical strategy on n+1 labels by protecting the additional label throughout. Since Wₕ = 2^((h+1)/2) + O(1), the established loss in this construction is asymptotically smaller than in that specific 2013 guarantee. This comparison concerns additive loss in the number of labels at fixed depth. It does not establish priority, an improvement over every intervening result, or the optimal value of the remaining gap. The construction uses Chang and Hwang's complete-rectangle result. See the [formal scope](FORMAL.md).
