# Explicit sufficient threshold for odd n

For odd n ≥ 3 the [Phase XII](../phase12/ADAPTIVE.md) proof admits a conservative explicit threshold. Write K=n+1, h=π/K, c=1/[K sin(h/2)], L=2^(n(n+1)), t=1/(100000 K⁴). In the [same model](THEORY.md),

    0 < δ/r ≤ t/(2L)   implies   E = cδ.

This is a sufficient interval. Its size is chosen for elementary estimates and carries no claim of experimental adequacy.

## Freedom to change the lift

As in Phase XII answer the first n−1 queries with the diagonal state. For query n consider all assignments of the first n−1 settings to distinct sites and hence their lifts Lσ(u). Put aσ equal to the Euclidean norm of BₙLσ as a real functional on the complex plane. Use any fixed perpendicular factors if a projection vanishes. Reply with the law induced by the lift maximizing aσ at u=δv, with v a unit normal giving positive response (arbitrary if all vanish). Thus the reported parity shift is δ max aσ.

Assume error strictly below cδ. The original centering estimate for this maximizing lift forces nonsingularity of the menu and

    R ≤ c √[(1+t²)/(1−t²)] ≤ c(1+2t²)<1,

where R maximizes over all assignments and signs. Indeed δ/(r−δ/c) ≤ t, and the estimate bounds min(R,1) by the displayed right side. Each |λⱼ| ≤ R by differencing two signed sums. Hence every |Aⱼ| > 2⁻ⁿ. Every transverse product gⱼ and every sine of a local azimuth difference in absolute value exceeds 2⁻ⁿ, since each factor occurs in at least one assignment. For any lift σ,

    aσ = 2ⁿ gₙ ∏_{assigned sites i} |sin(θᵢₙ−θᵢ,σ(i))|.

This follows from the trace product of equatorial axes, maximizing over the free last axis. Consequently max aσ / min aσ ≤ L. After seeing the last setting we may use **any** lift. Its centering line has perpendicular coordinate s = δ max aσ/aσ ∈ [δ,Lδ]. The full earlier reports agree because only parity changes.

## Angular stability from a perimeter deficit

Take the assignments minimizing each |Aⱼ|, hence Σ|λⱼ|≥1. Let R* ∈ [c,R] be the signed radius for these assignments. Divide their zonotope by R*. Its perimeter is 4Σ|λⱼ|/R*, at least 4/[c(1+2t²)]. Order its 2K outward edge normals around the unit circle, retaining repeated normals for parallel segments. For a segment use both normal directions with multiplicity. On each intervening arc of width αᵢ∈[0,π], the support function is the projection of one vertex zᵢ. Write mᵢ for the unit direction of the arc midpoint.

Integrating support gives the perimeter, also directly by integrating each absolute generator projection. The contribution per arc is f(αᵢ) zᵢ·mᵢ with f(x)=2 sin(x/2). Since 2K f(h)=4/c, the two nonnegative deficits

    Σ [f(h)+f′(h)(αᵢ−h)−f(αᵢ)]  and  Σ f(αᵢ)(1−zᵢ·mᵢ)

sum to at most 8t²/c ≤ 16t². If |αᵢ−h|≥d=h/(100K), its tangent loss is at least h d²/(8π), using −f″(x)=sin(x/2)/2 ≥ h/(4π) on [h−d,h+d] and monotonicity of the loss outside. This exceeds 16t². All widths thus differ from h by less than d, excluding degeneracies.

Choose any maximal-length vertex, now of unit length. Its direction is within h/10 of its arc midpoint, since otherwise the second loss is at least (h/π)·2(h/10)²/π² > 16t² by f(αᵢ) ≥ h/π and 1−cos x ≥ 2x²/π² for |x|≤π. Every arc midpoint differs from each edge normal by a half-integer multiple of h up to 2Kd. Since K is even, rotating that normal by π/2 adds an integer multiple of h. Thus the angle from the vertex to any generator line is at least h/2−2Kd−h/10 > h/4.

## Closing the bound

Use the lift matching the assignment of the final generator, leaving free the site assigned to query n. Its kernel line is exactly that generator line. Take the signs of the chosen vertex, giving perturbation δΣ sⱼDⱼ, with target magnitude δR* and other magnitudes at most δR*/c by the polygon inequality. Orient the target unit direction w to have positive projection on the lift normal v. Then v·w ≥ sin(h/4) > t. Center at u=sw/(v·w). Its length is at least δ and at most Lδ/t ≤ r/2. All entries fit in the disks and the target half-gap equals δR* ≥ cδ, a contradiction.

The use of the classical signed-sum perimeter estimate is documented in [Phase XI](../phase11/COMPLEX.md). The explicit arc estimates above are written arguments only.
