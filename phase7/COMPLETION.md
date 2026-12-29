# What can be closed after a prefix?

Use [phase VI notation](../phase6/CAPACITY.md). At a node with d remaining questions write P=2^d. A completion certificate is a tree of legal cuts down to any terminal family below. Each terminal is checked with its own remaining budget. All bounds are sufficient, and restricting a tree to fewer targets is always permitted. These are written arguments. The programs test instances and arithmetic, without formalizing the proofs.

## Counting is insufficient even at the designated depth

U₉=30 and U₈=21. Select 21 real sites. The negative residual R(9,21) has 234 targets. The prefix length floor(.52 log₂ 30) is two. Select (6,15), producing children of sizes 111 and 123. Inside the first select (6,7), producing 63 and 48. Inside the second select the three previously unselected clique sites and 18 independent sites (12 previously selected and six unselected), producing 60 and 63. Every prefix node fits. But the first grandchild is R(6,7), with six tests left. Neither 31 nor 32 occurs among x(x+1)/2+xy for x≤6, y≤7. Hence this prefix cannot finish. This refutes the implication from counts alone, not the existence of a good prefix or the specific asymptotic construction. The width 30 itself is attained.

## A row invariant with freely routable leaves

Consider a universal looped hub u, a bipartite exterior with parts A,B and t further sites adjacent only to u. There are no other loops. Set r=1+|A|, s=1+|B|. Think of one row for u containing its loop and edges to B, and one row per a in A containing au and its edges to B. Their loads are s and 1+deg_B(a). The t private edges are extra. Write D(x) for upward dyadic rounding. If total mass fits P, either of these conditions suffices

    D(s) + Σ_a D(1+deg_B(a)) ≤ P
    D(r) s ≤ P.

For the first, place the rounded row blocks consecutively in decreasing size in P binary leaves. Alignment follows from divisibility. For the second, assign each row a block of size P/D(r)≥s. At every branching before reaching a row block, include u and B and exactly the A rows routed to yes. Orient the tree so u's own row always goes to yes while live. Its loop and all its B edges therefore move together. Distribute private edges to arbitrary unused slots, including unused capacity inside a row block, by selecting their endpoints independently at each cut. An empty block with only private edges is a star. In the u block, subsets containing the loop are freely selectable. In a regular row block one can include u and a and freely select the other edges, so any subset containing au is possible. In both cases balanced binary splitting finishes, orienting toward the distinguished edge while present. With no hub or private edges, the same proof uses ordinary rows and loads deg_B(a). Either part can play the role of rows.

## A denser criterion for complete exteriors

Let C(r,s,t) denote the complete exterior K(r−1,s−1) in this construction, of total size rs+t. An incomplete exterior is covered by restriction if the completed mass fits. Let H(r,s,t) denote a loopless rectangle K(r,s) with t private leaves attached to one distinguished column.

First, H fits whenever rs+t≤P and t≥(r−1)⌈log₂ s⌉. We use [Chang and Hwang (1981)](https://doi.org/10.1137/0602005) for ordinary complete rectangles. A disjoint star can be added up to any free capacity by routing its edges independently to unused leaves of a depth-d tree, extending short paths with vacuous questions on the rectangle as needed.

For s=1 the hook is a star. Otherwise put B=P/2 and j=max(1,s−floor(B/r))≤ceil(s/2). Select all rows, j columns including the distinguished column and t′=min(t,B−rj) private leaves. If j=1 then r≤B. If j>1 then B−rj=P−rs−(B mod r)≥t−r+1≥0. The no child is a disjoint rectangle and star, of mass at most B by the choice of j if t′=t, and by total mass otherwise. The yes child is a star if j=1. Otherwise t′≥t−r+1 suffices for the smaller hook because the logarithmic ceiling drops by at least one. This proves induction.

For C set L=⌈log₂ s⌉ and q=floor(P/(s+L)). A further sufficient invariant is

    rs+t ≤ P,    q ≥ 1,    r ≤ q−popcount(q)+1.

Pad t to P−rs. For r=1 use a star including its loop. Otherwise q≥2. Write m=floor(q/2) and k=min(r−1,m). Select u, all B sites, r−k−1 regular rows and P/2−(r−k)s private leaves. The negative child is H(k,s,P/2−ks), with u as distinguished column. It has at least kL private leaves. The affirmative child is C(r−k,s,P/2−(r−k)s). Its new quotient is m. The identity q−popcount(q)=2m−popcount(m) gives r−k≤m−popcount(m)+1≤m, so both allocations fit and induction applies. One can exchange r and s. This proof uses only the cited complete-rectangle theorem, without assuming optimality for all bipartite graphs.

## The first obstructive clique size is five

In R(a,b), selecting a−1 clique sites and y independent sites leaves R(a−1,y) on yes and C(a,b−y+1,y) on no. The unselected clique site is the hub. For a=1 use a star. For a=2 choose y=b. Both children are stars of sizes b+1 and b+2, within half capacity. For a=3 and d=3 only b=0 is possible and the split gives R(2,0) and a size-three star. In the remaining cases pad b to floor((P−T(a))/a), d≥4.

* For a=3 choose y=P/4−2. Yes has P/2−1 targets. The padded total is at most P−1, so no fits. Also y≥b−y+1 since b≤P/3−2 and P≥16 (at P=16 check b=3). Thus 4(b−y+1)≤P/2 by the no count.
* For a=4 choose y=floor((P/2−6)/3). Yes has between P/2−2 and P/2 targets. The padded total is P−2 and no fits with four rows. In both cases 0≤y≤b follows by substitution.

Apply the preceding dyadic row criterion on no and induction on a on yes. This proves counting optimality for every b when 1≤a≤4. [Phase VI](../phase6/CAPACITY.md) excludes counting optimality for R(5,48) and infinitely many more at a=5.

## Finite audit

Run python -m phase7.completion. The program follows the actual phase VI search, takes the first negative answer and the next floor(.52 log₂ N) levels, then checks the terminal criteria, continuing with stored decisions where necessary. It uses the independent transition reconstruction. Counts of terminals and cuts are per distinct ordered quotient and depth within each run. These finite prefixes need not coincide with the asymptotic construction. At depth 20 none of the 32 frontier paths closes immediately. Up to 12 further explicit decisions out of 14 are needed by this checker. The invariant is useful on subfamilies. It leaves the general step from the logarithmic prefix to these subfamilies unresolved.

## Exact classification for five universal sites

For every b≥0 let h=⌈log₂(15+5b)⌉. Then R(5,b) needs exactly h questions except when

    15+5b = 2^h−1,

in which case it needs h+1. Equivalently the exceptions are b=(16^j−16)/5 for j≥1. Here h is always at least four. The no-split argument of phase VI handles h divisible by four from eight on. For h=4 the only b is zero and neither 7 nor 8 is triangular. The [general upper bound](DUMMY.md) supplies h+1 in all exceptional cases.

For the converse, first take h≥10, P=2^h. Enlarge b to the greatest b′ with 15+5b′≤P−2. This is possible in the nonexceptional case since 5 does not divide P. Choose four clique sites and y=P/8−3 independent sites. The affirmative branch has 10+4y=P/2−2 targets and closes by the four-site theorem. The negative branch is C(5,s,y) with s=b′−y+1. Its mass is at most P/2. Indeed b′≥(P−21)/5 ensures y≤b′, and b′≤P/5−3 gives

    1 ≤ s ≤ 3P/40+1 ≤ P/8,
    6(s+⌈log₂ s⌉) ≤ 9P/20+6(h−2) ≤ P/2.

The last step uses 120(h−2)≤2^h, true at ten and preserved by doubling. Consequently the cone quotient with budget P/2 is at least six. The function q−popcount(q)+1 is weakly increasing since adding one increases the population count by at most one. At six it equals five. Thus the negative branch closes and restricting removes the padded sites.

The finite bridge uses verified decision trees for (h,b′) equal to (5,3), (6,9), (7,22), (8,47), (9,99). Each is the largest nonexceptional width at its depth. Run python -m phase7.five to regenerate the witnesses and replay every cut and leaf independently of the search transitions. This is a computer-assisted written proof. Its finite checks, the positive construction and the imported rectangle theorem are outside the Lean certificate. It classifies R(5,b), not all boundary widths.
