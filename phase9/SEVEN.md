# The seven-site transition

Write R(a,b) for a looped universal clique on a sites joined to b independent loopless sites. Use containment tests, counting a loop as one hypothesis. The following is a written proof using the [six-site argument](../phase8/GROWTH.md), [five-site construction](../phase8/FORMAL.md) and their terminal families. The seven-site claim is outside the Lean proofs.

**Classification.** Let h be the least depth with P = 2^h ≥ 28+7b. The optimum for R(7,b) is h except at b=0 or 28+7b=P−1, where it is h+1. The latter sequence starts at 5, 69, 581 and 4677. Equivalently it is (8^j−29)/7 for integers j≥2. The upper bound of one extra test comes from the [ordered construction](../phase7/DUMMY.md).

## Exclusion and small cases

At b=0 the mass is 28. A first cut at depth five needs between 12 and 16 affirmative targets. The only triangular number there is 15. Its affirmative child R(5,0) fails at depth four. At h=6 and b≤4, pad to b=4. Select four clique sites and all independent sites. The children R(4,4) and R(3,8) both fit at depth five.

When 28+7b=P−1, P≡1 modulo seven, so h is a multiple of three. A first selection of x clique and y independent sites must have mass T(x)+xy equal to B=P/2 or B−1. For x≤3 the maximum 6+3b is below B−1. At x=4 the mass is 2 modulo four. At x=7 it is divisible by seven while B≡4 modulo seven. At x=5 or 6 it is divisible by five or three, respectively, and cannot equal B. But if it equals B−1, the affirmative child is forbidden by the exact five- or six-site theorem. This is a recursive obstruction even where a balanced first cut exists.

## Construction for h≥7

Pad b to floor((P−30)/7), which covers every nonexceptional case because seven never divides P. Set D=P/4, M=P/8, J=P/32, so M=4J. Select four clique sites A and y=M−3 independent sites Y. Call the remaining m=b−y independent sites L. Yes gives R(4,y) of mass P/2−2. No has three looped universal hubs over the rectangle A × L and y private sites adjacent only to the hubs.

In that no child select two hubs, i of the four rows A, all of L and z members of Y. Let q=y−z, let s=m+1 and let t=M−(i+1)s. The entries follow from P modulo seven. In each row m≥1 and 0≤t≤z≤y.

| h mod 3 | P | y | i | z | q | t |
|---|---|---|---|---|---|---|
| 0 | 56m+120 | 7m+12 | 4 | 4m+9 | 3m+3 | 2m+10 |
| 2 | 56m+88 | 7m+8 | 4 | 4m+5 | 3m+3 | 2m+6 |
| 1 | 56m+72 | 7m+6 | 3 | (9m+9)/2 | (5m+3)/2 | 3m+5 |

The last row has m odd. For either choice of i, the affirmative child has two looped universal hubs over the rectangle on i rows and m columns plus z private sites. Its mass is 3+2i+(i+2)m+2z, equal to D−1 for i=4 and D for i=3. Select one hub, all i rows and m columns, and t private sites. This gives the cone C(i+1,s,t) of mass M on yes and C(2,z−t+1,i+m+t) of mass at most M on no. The notation C(r,s,t) means a universal looped hub over an (r−1) by (s−1) rectangle and t private leaves. At i=4 we have 6s≤M, sufficient for C(5,s,t). At i=3 we have 4s≤M, sufficient for C(4,s,t). The two-row cone always fits at its information bound.

## Second negative child

At i=4 the child is C(3,q+1,4+m+z). Its mass is at most D because the first negative child has at most 2D−1 targets in these two residue classes. Also 4(q+1)≤D, so the four-block criterion finishes.

At i=3 the remaining hub v is looped and universal. Besides its incident edges there are two rows (the two previously selected hubs), q ordinary columns (unselected Y), one exceptional column e (the unselected A site), all edges from the rows to these q+1 columns, and all m edges from e to L. The 3+z sites from the selected A and selected Y see only v. The total is 3(q+2)+2m+3+z=D.

Select v, the two rows, e, J−2 ordinary columns, and J of the private sites. This is feasible because J≥4, J≤3+z and r=q+2−J=(3m+5)/4≥0. Yes is C(3,J,J), which fits M=4J. No is loopless and bipartite. Its row vertices are v, the two rows and e. The r remaining ordinary columns see v and both ordinary rows, L sees v and e, and the remaining private leaves see v. Excluding private leaves the four row loads are r+m, r, r and m. Each is at most J since r+m=(7m+5)/4=J−1.

Use two tests to assign each row its own J-slot block. Keep all nonprivate columns selected and orient both tests so v is selected. Each private leaf can therefore be routed independently into any unused slot. There are exactly enough slots because the mass equals M. Within a block we have one row star and possibly private edges on v with disjoint column labels. Selecting both centres and arbitrary column subsets permits unrestricted binary search. This completes the construction.

Run python -m unittest phase9.test_seven from the repository root. Tests check the arithmetic through depth 4096, replay small positive trees independently and reconstruct the two initial cuts and exceptional final bipartite branch on labelled targets. These computations supplement the all-depth argument.
