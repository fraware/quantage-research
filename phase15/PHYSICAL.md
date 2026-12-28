# Which calibration resolves the detector collision?

[Phase XIV](../phase14/PHYSICAL.md) allowed different unknown correlated channels. Even perfect marginal error information left the two hypotheses compatible with identical observations in the published-rate example. A reference experiment changes the observation space. This note gives two fixed-design certificates, each relying on explicit physical promises. All numbers are conditional calculations or arithmetic fixtures. No measured calibration or QPU results were supplied.

## Statistical experiment

Draw an eight-bit true word from a fixed distribution w. Let p be its vacuum probability. The classes are p ≤ P = .532496192510786 and p ≥ Q = .613245755097214, from [the previous witness](../phase13/prep_witness.json). Treat these as input assumptions. They need a separate derivation if controls or dissipation change. For each true word x let cₓ be the probability of reporting the entire vacuum word. Within-shot errors may be arbitrarily correlated. Independent science shots have mean vacuum frequency Σ wₓ cₓ. Reference shots labelled x have mean rₓ. Drift d bounds |cₓ−rₓ| for every used label. Include in d the TV error of imperfect reference preparation by contraction, together with changes of readout context. Labels must correspond to the same trap order, basis, timing and filtering. Fix all designs and shot counts before data collection. Require independent reference and science shots, stable laws and an externally justified d. This is stronger than the history-dependent sampling in Phase XIV.

## One vacuum reference and trusted leakage bounds

Suppose c₀ ≥ a and cₓ ≤ b for every x≠0, with a≥b. Per-input bounds on false positives and false negatives justify choosing a = max(0, 1−8 FP) and b = FN since at least one true one must flip. These must hold conditionally, including on inputs never prepared for calibration. No site independence enters.

Use T = S − P R, observed science vacuum frequency minus P times reference vacuum frequency. In expectation,

    null          E T ≤ U = (1−P)b + Pd
    alternative   E T ≥ L = (Q−P)a − Pd.

Indeed, the null mean of S is at most P c₀+(1−P)b and the alternative mean at least Q c₀. Subtraction cancels the nuisance term common to the science and reference laws up to drift. With gap g=L−U>0, select the alternative for T≥(L+U)/2. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds either wrong decision by exp(−g²/[2(1/N+P²/M)]) for N science and M reference shots. For fixed N+M the denominator is minimized at M/N=P by Cauchy–Schwarz. Round N=6(1+P)/g² and M=PN independently upward to give error ≤exp(−3)<.05. This optimizes the continuous sufficient allocation for this rule. It does not prove sample optimality.

| Conditional a, b | Drift d | Science | Reference | Total |
|---|---:|---:|---:|---:|
| .92, .05 | 0 | 3,548 | 1,889 | 5,437 |
| .80, .10 | 0 | 28,861 | 15,369 | 44,230 |
| .80, .10 | .005 | 58,620 | 31,215 | 89,835 |
| .80, .10 | .010 | 177,405 | 94,468 | 271,873 |

**Sharp boundary in this scalar envelope model.** Set d* = ((Q−P)a−(1−P)b)/(2P). If d*>0 and a+2d*≤1, then d≥d* permits an exact collision. Under the null choose p=P, c₀=a+2d* and leakage b. Under the alternative choose p=Q, c₀=a and leakage zero. In both experiments r₀=a+d*. Science means agree since P(a+2d*)+(1−P)b=Qa. Put all nonvacuum outputs on one common word. Both full-word experiments then agree at every sample size. At a=.80 and b=.10, d*=.01675999713356. This construction allows different channels and assumes only scalar envelopes. The common-word assignment need not obey individual bit error bounds or quantum reachability.

## All reference inputs with no leakage promise

Calibrate one joint event on each input. Write R₀ for vacuum reference frequency, u and v for minimum and maximum observed nonvacuum reference frequencies. In the population, at fixed p the interval p r₀+(1−p)[min rₓ,max rₓ] is exact at zero drift by mixing the two extremizing nonzero rows. Given an interval of possible p values, its population extrema occur at endpoints. This is sharp for the scalar projection. Full word histograms with additional structure may resolve overlaps.

With finite counts use M₀ vacuum references, m the smallest nonzero row sample size and N science shots. Form

    h(p) = d + √(2(1/N + p²/M₀ + (1−p)²/m))
    lower(p) = p R₀ + (1−p)u − h(p)
    upper(p) = p R₀ + (1−p)v + h(p).

For each class take the minimum lower and maximum upper at its two p endpoints and clip to [0,1]. Exclude the class if S is outside. If both are excluded, reconsider the gap region and model. If neither is excluded, abstain.

**Confidence argument.** For the true fixed w the single contrast S−Σ wₓRₓ has absolute mean ≤d and sum of squared ranges ≤1/N+p²/M₀+(1−p)²/m since Σₓ≠₀ wₓ²≤(1−p)². Two-sided Hoeffding bounds failure by 2 exp(−4)<.037. On the same event every interval of p containing the truth retains it, because the empirical mixture sits within the observed extrema and h is convex as a norm of an affine vector plus a constant. Hence the lower envelope is concave and the upper convex. Rounding each endpoint radius upward preserves coverage. No 256-fold testing penalty is needed for this projected confidence statement. The bound is uniform over fixed populations and provides no simultaneous inference on 256 individual channel rows. Selecting the score, reallocating shots or stopping after inspecting data invalidates this derivation.

**Why missing rows matter.** If one nonzero row is unknown, take r₀=c₀=.8 and all observed nonzero rows with zero leakage. Assign the missing row leakage (Q−P)·.8/(1−P)≈.13818. With this very same channel, null nonvacuum mass on the missing row and alternative nonvacuum mass on an observed row give identical science means at P,Q. Use a single output for all nonvacuum reports. This shows worst-case ambiguity even for full words. Trusted structure is needed to justify sparse references.

## Hardware and replay

[Pasqal's QPU tutorial](https://docs.pasqal.com/pulser/tutorials/qpu/) displays a FRESNEL_CAN1 example with 1,000 runs per job, global Rydberg control and default model rates .025 and .10. [NoiseModel](https://docs.pasqal.com/pulser/apidoc/_autosummary/pulser.noise_model.NoiseModel/) describes simulation parameters. [Results](https://docs.pasqal.com/pulser/results/) describes sampled outputs. None of these supplies matched per-input calibration histograms, preparation certificates or drift guarantees for this experiment. Global controls alone do not establish preparation of 256 labelled words. Even the .80/.10 zero-drift design would span at least 29 science and 16 reference batches of up to 1,000 shots. Cross-batch stability, phase randomization and accepted preparation must be checked first. Phase XIV pulse failures remain outstanding.

Python 3.12 standard library only. Run from repository root.

    python -m phase15.physical | diff phase15/physical.json -
    python -m phase15.physical --input bundle.json

[Stored output](physical.json) uses deterministic histograms solely to exercise all four exclusion outcomes and fixed-design arithmetic. No RNG. The bundle is a JSON object with mode "all", science histogram, references mapping all 256 input words to histograms, and drift. For mode "paired" replace references by a single reference histogram and add floor and leakage. Encode fractional probabilities as strings. Each histogram maps eight-character binary output labels to nonnegative integer counts. Omitted labels count as zero. The caller must reconcile totals to preregistered shot records and independently validate hardware, timing, preparation, ordering and provenance. The script checks structure and arithmetic only.

## Sharp distance below the collision and a smaller certified budget

Write observations as the pair (science vacuum mean, reference vacuum mean). In the scalar model let t=g/(1+P) for g>0 and assume a+2d+t≤1. Every alternative and null pair differs by at least t in maximum coordinate distance. The contrast changes by at least g and its absolute change is bounded by (1+P) times that distance. Equality holds. Choose the alternative true vacuum mass Q, response a, leakage zero and reference a+d. Choose the null mass P, response a+2d+t, leakage b and reference a+d+t. Science means differ by exactly t and reference means by −t in the same orientation. Thus no other contrast normalized to unit Lipschitz constant in that metric improves the worst separation. This geometric optimum does not assert minimax sample complexity. [Lean](../formal/JointReadout.lean) checks scaled integer implications and identities. [Linear programs](verify_design.py) independently minimize separation over the two projected classes.

For reference mean at least a−d, set z=max(1/2,a−d), v=z(1−z). Reference variance is at most v. The weighted centered sum has variance at most V=1/(4N)+P²v/M and summands bounded by B=max(1/N,P/M). One-sided [Bernstein](https://www.ub.edu/focm2017/slides/Tropp.pdf#page=12) at g/2 bounds each error by exp(−g²/(8V+4Bg/3)). Thus 24V+4Bg≤g² suffices for either error below .05. At fixed total this left side is convex in N as a sum and maximum of positive reciprocals. Adjacent integer comparisons locate its minimum. Adding a shot cannot increase the optimum. Binary search gives the least integer total for this sufficient inequality, verified on both sides by rational arithmetic.

At a=.80,b=.10,d=0 the [result](design.json) is 26,994 science plus 11,699 reference shots, a total of 38,693. At .92,.05 and zero drift it is 3,052 plus 973. Use phase15.design.decide with rational parameters and the exact fixed sample sizes for this alternative design. Select one rule before observing data. The phase15.physical paired CLI retains the original Hoeffding rule. These designs do not validate the input promises. No measured detector data were used.
