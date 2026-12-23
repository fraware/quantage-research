# Capacity, boundary residuals and the first levels of a decision tree

We count paired deterministic questions as in [Phase V](../phase5/README.md). Every question selects a subset. Its affirmative answers are the induced edges, including loops for singleton targets. The other answers delete those edges. Put T(n)=n(n+1)/2. The necessary width ceiling satisfies U₀=1 and

    Uₕ = max { n | T(n) ≤ T(Uₕ₋₁) + 2^(h−1) }.

This is the classical two-defective ceiling shifted by one label. See [comparison and strict residual separation](SEPARATION.md). We establish a reduction, a closed form for the ceiling, a family of failures of an auxiliary conjecture, and a logarithmic prefix result. The full sufficiency question remains open. The arguments below are written proofs except where explicitly linked to Lean. No priority claim is made.

## The exact obstruction to sufficiency

Write R(a,b) for a looped universal clique C of size a joined to b independent loopless sites B. There are T(a)+ab hypotheses. Let Mₕ be the actual maximum width at depth h. Then M₀=1 and

    Mₕ = max { n ≥ Mₕ₋₁ | R(n−Mₕ₋₁,Mₕ₋₁) is solvable at depth h−1 }.

Indeed the affirmative child at the root has width at most Mₕ₋₁. Enlarge the root question to exactly that many sites. The new negative child is a subset of the old one and can reuse its tree by restriction. The affirmative child has a tree by definition. Conversely graft those two children onto the question. An empty negative branch needs no tests. Padding fictitious inactive sites proves downward closure. Thus universal equality M=U is equivalent to feasibility of precisely the boundary residuals R(Uₕ−Uₕ₋₁,Uₕ₋₁) for all h. In particular failure in an arbitrary reachable residual does not settle it.

At depth 11 on 62 sites the only possible first size is 43, by T(42)+1024 < T(62) and U₁₀=43. The residual R(19,43) has 1007 targets. A second question selecting x clique sites and y independent sites must have 495 ≤ T(x)+xy ≤ 512. Zero in either group is impossible. At x=19 the neighboring values are 494 and 513. At y=43 they are 485 and 539. Thus every successful tree must split both groups here. A one-class-at-a-time induction already fails at this width.

## Closed form and slack

For p=2^k and k≥3,

    U(2k−1) = p−2
    U(2k) = v = floor((sqrt(8p²−12p+9)−1)/2).

Start with U₅=6 by iteration. From the odd formula T(v) ≤ p²−3p/2+1 < T(v+1). The upper bound is below T(3p/2), so v+1≤3p/2. Hence T(v)>p²−3p+1 and T(v)<p²−p. Adding p² puts the next ceiling at 2p−2, proving the induction. In particular 2^k−2 is the *upper bound* on width at depth 2k−1. It is not being assumed attainable.

Let N=Uₕ and s=2^(h−1)−T(N)+T(Uₕ₋₁) be the unused capacity in the negative branch. For every ε>0, s>N^(1−ε) for all sufficiently large h. For h=2k+1, the preceding inequalities give s>3p/2−v−1, linear in p since v/p→√2. For h=2k this assertion uses [Schlickewei's p-adic Subspace Theorem, statement 2.5](https://ora.ox.ac.uk/objects/uuid%3Aa23ad776-81d2-4fcb-8c63-4923295ab0c5/files/d9z903046r#page=24).

Here are the details of the non-elementary step. The positive real solution r of T(r)=p²−3p/2+1 equals √2 p−3√2/4−1/2+O(1/p). If s≤N^(1−ε) infinitely often, take 0<ε<1 without loss. Since r−v=2s/(r+v+1), the linear form L=v−√2 p+(3√2/4+1/2) is O(p^(−ε)) on that subsequence. Apply the theorem to integer vectors (p,v,1), using the independent real forms X,Z,Y−√2 X+(3√2/4+1/2)Z and the three coordinate forms at 2. The product is at most p |L| / p since |p|₂=1/p. This is below the height to power −ε/2 eventually. One proper rational subspace must contain infinitely many vectors. Dividing a nonzero rational relation by p and taking the limit forces both leading coefficients to vanish by irrationality of √2, then the constant vanishes. Contradiction. This argument supplies no practical cutoff.

## Partial sufficiency theorem

For all sufficiently large h, at width N=Uₕ the boundary residual has a prefix of L=floor(0.52 log₂ N) binary questions along **every** path. Every node at level j≤L contains at most 2^(h−1−j) hypotheses. Thus no fixed number of rounds of counting-based lookahead can disprove sufficiency at arbitrarily large boundaries. This does not show that the remaining subtrees can be completed. The asymptotic threshold is ineffective here. The proof uses the slack estimate above.

### Invariant and local splitting lemma

In a residual on n≤N sites, distinguish a looped universal clique C of size a and an independent class B of size b whose members have precisely C as their neighborhood. The other r=n−a−b sites are called exterior. Suppose b≥2a and ab/N tends to infinity. We will split M surviving hypotheses within O(min(a,√n)) of half. The affirmative child retains at most .85n sites. Its C size is between .59a and .66a, and the negative child's C size is between .34a and .41a. Both children retain at least .82b members of B.

Let x,y be the selected counts in C,B. Select D exterior sites inducing F edges, including any loops. The affirmative size is exactly

    f(x,y) = T(x)+xy+Dx+F.

Begin with real counts and D=F=0. Set y₀=.83b and choose x₀ so T(x₀)+x₀y₀=(T(a)+ab)/2. Substitution at .60a and .65a shows .60a<x₀<.65a for large a. Indeed the differences from the target are −.07a²+.05a−.002ab and −.03875a²+.075a+.0395ab respectively.

There is a subset of at most .84r+O(1) exterior sites which brings f to at least M/2. For large r, a uniformly chosen ceil(.84r)-subset retains every exterior edge with probability above 1/2, loops included, and the expected cross contribution is at least .60·.84 ar>ar/2. For bounded r use all exterior sites. Add members of such a subset one by one until reaching half. The first crossing has discrepancy O(n) because one vertex changes at most n incidences. Freeze D,F. At x₀ replace y₀ by y(x₀) on the curve

    y(x)=(M/2−T(x)−Dx−F)/x.

This adjustment is O(n/a)=o(b). If a<√n round x₀ first and solve for y again. This changes y by another O(n/a). Rounding y gives O(a) edge error.

For a≥√n let H=−y′(x₀)=(x₀+y(x₀)+D+1/2)/x₀. We have H≥1, H=O(n/a) and b/H=O(a). On an interval of radius ηb/H around x₀ for a small fixed η, x is comparable to a, the slope has magnitude O(H), and the curvature is comparable to H/a. Indeed y″(x₀)=(2H−1)/x₀ and y″(x)=y″(x₀)(x₀/x)³. Choose η small enough that throughout this interval x lies strictly inside [.59a,.66a] and y inside [.82b,.84b], with margins proportional to a,b.

On its middle half the slope varies by Ω(b/a), bounded below by a positive constant. Thus some point t has rational slope u/q with bounded positive denominator. At an integer immediately to the right of t consider the tangent line's ordinate. Step by q, keeping the tangent ordinate fixed modulo one, until the deviation above the tangent reaches the distance to the next integer (zero allowed). The curvature lower bound ensures travel O(1+√(a/H)). This fits within the remaining interval since H/b=O(n/(ab))=o(1) and √(aH)/b=O(√n/b)=o(1), using b≥2a and ab≫n. The overshoot at the first crossing is O((H/a)(1+√(a/H))) by integrating the derivative of the deviation over the last bounded step, or from t for an immediate crossing. Choosing that integer ordinate changes the edge count by O(H+√(aH))=O(√n), and leaves the counts inside the stated ranges.

In the affirmative child retain selected C, in the negative child unselected C. Crucially, retain **selected B in both children**. Its neighborhood in the negative child is exactly unselected C, since only selected-selected edges were removed. Both retained cliques are universal with loops. Thus b≥2a persists. The affirmative width is at most .66a+.84b+.84r+O(1)≤.85n eventually. The negative width is at most n.

### Iteration

Initially a=N−Uₕ₋₁ and b=Uₕ₋₁, both linear in N and b/a→1+√2. Along every path through level L, ab≥Ω(N²(.34·.82)^L). This is larger than N by a growing power since .52 log₂(1/(.34·.82))<1. The lemma therefore applies uniformly.

Let j be the level and s the number of affirmative answers on the path. Write eⱼ for the local discrepancy. With constants independent of h and the path,

    2^j eⱼ ≤ O(min(√N · 2^j · .85^(s/2), N · 2^j · .66^s · .41^(j−s))).

For j≤.4 log₂ N the first bound is O(N^.9). If s≥.4j, the first is O(N^α) with α=.5+.52 log₂(2·.85^.2)<1. Otherwise, when j>.4 log₂ N, the second is O(N ρ^j) with ρ=2·.66^.4·.41^.6<1. These strict inequalities can be checked by raising to integer powers. Summing over j≤L costs O(N^(1−δ)) for some δ>0, absorbing the logarithm.

If the current slack is sⱼ, either child has slack at least sⱼ/2−eⱼ. Charging each discrepancy back to the root thus costs at most twice the preceding sum along a path. Apply the root slack estimate with ε<δ. Every node satisfies its remaining capacity constraint. Both branches are nonempty because each keeps a nonempty clique.

## Why counting alone fails away from the boundary

Take h=4r≥8 and b=(2^h−1)/5−3. R(5,b) has 2^h−1 targets but needs h+1 questions. The first affirmative count is T(x)+xy with x≤5,y≤b. It must equal 2^(h−1) or one less. For x≤2 it is too small. For x=3 it is divisible by 3, for x=4 it is 2 modulo 4 and for x=5 it is divisible by 5. Neither candidate meets any condition. [Lean noSplit](../formal/Constructive.lean) checks this arithmetic for the entire family. Order the five clique sites first. The minimum costs at most three suffix questions and the maximum at most h−2 more since b+5≤2^(h−2). These are genuine one-negative-answer residuals. Their shapes differ from the boundary family.

More generally fix a≥5 with 4 not dividing a. Take h large and a multiple of a!, so 2^h is 1 modulo each odd m≤a by Euler's theorem. Then b=(2^h−1)/a−(a+1)/2 is integral, including when a is twice an odd number. R(a,b) again has 2^h−1 targets. In twice the first affirmative count x(x+1+2y), an odd divisor of x above one cannot divide either 2^h or 2^h−2. For x a power of two ≥4, the undoubled count is x/2 modulo x instead of 0 or −1. The cases x≤2 are too small for large h. The ordered minimum construction reserves one dyadic block of size ceilPowerOfTwo(j) for each j from b+1 to b+a, totaling less than 2^(h+1). Hence h+1 is exact here as well.
