# A periodic reserve for growing cliques

Use the [phase VIII definitions](../phase8/GROWTH.md). For h≥32 the counting width W and actual width M satisfy

    Wₕ − (h−7) ≤ Mₕ ≤ Uₕ ≤ Wₕ.

Here U is the [positive-branch ceiling](../phase6/CAPACITY.md). This is a written proof with finite integer checks. The Lean proof still gives 3h. The argument below concerns sufficient conditions. It neither gives a constant gap nor decides equality with U.

## Potential and two legal moves

Let P=2^h, B=P/2, T(a)=a(a+1)/2. We prove that T(a)+ab+a rₕ(a)≤P suffices for R(a,b). Ignore a=0, which is empty. We always use rₕ(a)≥1+rₕ₋₁(a) in the inductive steps.

If T(a)+a rₕ₋₁(a)≤B, select all clique sites and y=max(0,b−floor(B/a)) independent sites. No gives a rectangle within B. Yes gives R(a,y), fitting by the displayed condition when y=0. Otherwise the decrease in potential exceeds B because a floor(B/a)>B−a and the reserve releases at least a.

In the other case select x clique sites and all independent sites. Yes gives R(x,b), no gives R(a−x,b+x). We will fit both child potentials in B. In this case

    P < a²+a(1+2rₕ₋₁(a)).

## Starting the induction

At depth zero certify only R(1,0) for positive a. Keep the largest certified integer b per row, or −1 for an empty row. Propagate a nonempty row by adding floor(B/a) via the rectangle move. Also maximize over 0<x<a the minimum of the preceding entries for x and a−x after subtracting x from the latter. Negative answers yield no witness. Downward closure justifies retaining one entry. At depth 20 all rows through the counting ceiling have deficit at most 10 from floor((P−T(a))/a), including missing rows. Hence r₂₀=10 works. [Code](frontier.py), [table](../runs/20261223-phase-ix/frontier.json) and [boundary witness checks](test_frontier.py) use integer arithmetic.

For 21≤h≤32 take the previous scalar reserve r plus

    Δ = 9/8 + 12h / 2^floor((h−1)/2).

At h=32 round the resulting reserve up to 24.75. This is safe because the sum of the correction terms even through infinity is 12·47/512, by grouping h=2k+1,2k+2 for k≥10. These reserves are below 3h. In the second case above a≥2^floor((h−1)/2), since otherwise a²+a(1+6(h−1))<P. Put s=b+r. Choose the largest x with T(x)+xs≤B. It is less than a by the case condition. The step to x+1 costs

    x+1+s ≤ √(2B+s²)+1 ≤ (√5/2)a+4r+3 ≤ aΔ.

Indeed s≤(a+1)/2+2r by the parent bound and P<a²+a(1+2r). Use √(2B)≤a+1+2r and the triangle inequality. The child potentials sum to at most P−aΔ, so maximality makes both fit.

## Periodic correction

Let f(z) for z>0 be invariant under doubling. On [1,2] linearly interpolate at 1+j/8, j=0,…,8, the values

    (199,107,200,115,0,0,0,0,199)/1000.

For h≥32 take rₕ(a)=h−7.25+f(a²). The depth 32 scalar result implies this initial condition. Each rectangle step releases exactly a. The periodic choice makes the other step affordable because the two children need different reserves at their new clique sizes.

At h≥33 in the second case, a≥2^floor((h−1)/2)≥65536 by the displayed bound on P and rₕ₋₁(a)≤h. Thus v=a²/P is in [0.998,2], since (1+2h)/2^floor((h−1)/2)≤69/65536. Put

    t=1/v−1/2,   d=√(1/v²+1/4),   X=d−t,   G(u)=u²/2+tu.

Then G(X)=1/(2v), G′(X)=d and 0.61<X<0.71. The key numerical inequality is

    d + X f(vX²) + (1−X) f(v(1−X)²) − f(v) ≤ 0.99.       (1)

Here are details certifying the continuum step. On the v-grid of spacing 1/100000, [test_grid](test_frontier.py) floors d and X to this same mesh by integer square root, then rounds the f values up on that mesh. It verifies an upper threshold of 0.986 for the resulting expression. Between a point and its lower grid point the total changes in d and X including flooring are at most 3 mesh units each, by differentiation. Both child arguments stay above 1/16 and each changes by at most 13 mesh units. On [1/16,2] the continuous f is 26-Lipschitz by its slopes and periodicity. The weighted average therefore changes by at most (26·13+0.2·3+1) units including rounding. The parent term costs at most 27 additional units. In total the error is below 0.004.

## Rounding a physical split

For analysis only, raise b to the real value at which the parent potential equals P. Both child potentials increase weakly, and the final cut uses the original integer b. Write u=x/a, K(w)=1+f(v)−f(vw²) for w>0, with wK(w)=0 at zero. Since P is dyadic, the two child potentials divided by a² are exactly

    G(u)−uK(u)/a,      1/v−G(u)−(1−u)K(1−u)/a.

Take the largest integer x in [0,a] for which the first expression fits 1/(2v). The floor of aX qualifies. Since 0.8≤K≤1.2 and d≥0.7, convexity gives u≤X+2/a, so x<a. If u≥X both fit immediately. Otherwise write w=u+1/a. Maximality gives

    a(G(X)−G(u)) < a(G(w)−G(u))−wK(w) ≤ d+1/a−wK(w).

By (1), XK(X)+(1−X)K(1−X)≥d+0.01. Replacing X by w in the first term and 1−X by 1−u in the second costs at most 2(1.2+4·26)/a, since each displacement is at most 1/a and the arguments of f stay above 1/16. This plus 1/a is below 0.01. Thus the right side is at most (1−u)K(1−u), as required for the second child. This proves the induction. Taking a=Wₕ−(h−7), b=0 works because T(a+h−7)≥T(a)+a(h−7).

## A limitation of the two moves

Even an improved implementation of just these two moves cannot deliver a constant column reserve for **every** residual. Let Lₕ be the largest certified b for three clique sites under precisely the recursion above. A nontrivial split of the clique leaves a child with two clique sites, forcing b≤P/4 by counting. Shaving instead gives Lₕ₋₁+floor(P/6). At h=6 the table gives L₆≥12. Thereafter shaving reaches at least P/4 by induction since P/8+floor(P/6)≥P/4 for P≥128. Hence from h=7 the loss P/3−Lₕ increases by the fractional part of P/6, alternating 1/3 and 2/3. Yet the unrestricted three-site family has an exact construction. This obstruction concerns a uniform residual invariant restricted to the two moves. It does not lower-bound the full-register gap. A strategy for equality must address the specific boundary residuals, including [R(19,43)](../phase6/CAPACITY.md), where both groups must be split.
