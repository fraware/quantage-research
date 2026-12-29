# Calibrating one decision under physical wire permutations

**Deployment remains blocked.** These are prospective budgets assuming a new device satisfies the stated conditions. No shots were taken. No matched calibration, timing records or routing validation were available. The [Phase XVII detector](../phase17/ROBUST.md) assumed a full calibration campaign. Here the historical experiment informs the choice of a new campaign. Every confidence statement concerns the latter.

## What needs to be measured

Use the binary event “report the all-zero word”. Arbitrary correlations across the eight bits are allowed. Preselect a physically implemented permutation group independent of the latent word. Uniformly sample a fresh group element before readout on each science shot. A word x then lands uniformly in its orbit O because every destination has the same number of preimages. The relevant false vacuum response is the maximum of the **orbit means** for nonzero words. The maximum is sharp under unrestricted distributions over nonzero words by concentrating mass on a maximizing orbit.

For each orbit separately, sample a uniformly random *physical* preparation word from that orbit on every calibration shot. Record one bit for the vacuum event. The detector response relevant to the mean is then probed directly. Neither the unseen response nor its upper bound needs to be monotone. No orbit can be discarded solely because its historical upper bound was small. Absent side information, two response maps agreeing everywhere except on one unprobed orbit give identical calibration observations while allowing that orbit's mean to vary from zero to one.

The groups here are identity (256 strata including vacuum), identity plus a fixed reflection (144) and eight cyclic shifts (36). The reflection assignment is hypothetical, chosen from the historical summaries **before fresh data**. Cyclic shifts generally violate the original geometry. A software relabeling of measured words leaves the event invariant and supplies no gain. Each orbit is keyed by its lexicographically smallest physical word in the phase XVII channel order.

## Choosing the tolerances

[Source tables III and VII](https://arxiv.org/pdf/2001.09980) describe IBM Melbourne, a superconducting device. Reuse the [historical empirical envelopes](../phase17/robust.py) only to specify design targets. Round the lower vacuum envelope down to L = 0.563 and each nonzero orbit average of the upper envelopes up to Uⱼ on a 0.001 grid. These are neither observations on a new device nor confidence bounds on its response.

Choose vacuum slack r > 0 and a common nonvacuum ceiling B > max Uⱼ. Define δ₀ = r and δⱼ = B−Uⱼ for the other strata. For each stratum take exactly

    nᵢ = ceil(2 kᵢ / δᵢ²)

shots. Set k₀ = 7 and use kⱼ = 12, 11 or 10 for 255, 143 or 35 nonzero strata respectively. Accept calibration only if the empirical vacuum rate is at least L−r/2 and each other empirical rate is at most Uⱼ+δⱼ/2. Freeze all choices including the group before new sampling. No optional stopping, selection among alternative groups, or retries on the same error budget.

For each stratum the empirical rate differs from the average of its conditional probabilities by more than δᵢ/2 with probability at most 2 exp(−kᵢ) by the conditional Hoeffding bound. The sum of these budgets is below 0.01 for each plan. No independence across strata is used. On simultaneous coverage a pass entails calibration means at least L−r at vacuum and at most B elsewhere. Furthermore if those predictable calibration means satisfy the stronger targets L and Uⱼ almost surely, coverage ensures passage. With weaker responses the probability of abstention is unknown.

## From calibration to inference

Use the same [physical assumptions and paired score](../phase17/ROBUST.md) as before, with the following precise transport requirement. On every science shot the conditional group-averaged response for each ideal physical orbit must differ from its corresponding calibration mean by at most e+h, charging calibration state error e and epoch drift h. This must hold for all histories, including conditioning on acceptance. Fresh preparation and route draws must be independent of latent states and pretrial detector conditions. Any routing effect beyond uniform averaging is charged separately by a total event discrepancy t. Off-diagonal effects, loss and preparation context need independent bounds. Repeated vacuum references need their own error and within-pair drift bound d, valid even conditional on the preceding science outcome.

Use a = L−r−e−h and b = B+e+h. P and Q include the science preparation allowance. Require a ≥ b and positive separation

    g = (Q−P)a − (1−P)b − 2Pd − 2t.

Apply the same fixed midpoint rule to the paired mean of X−P Y with

    m = ceil(6.44 (1+P²) / g²)

pairs. The two centered increments in each pair have conditional ranges 1 and P. The per-hypothesis probability of a wrong decision on a valid calibration path is bounded by exp(−3.22) < 0.04. A union bound with calibration failure gives **unconditional** wrong-decision probability below 0.05, counting abstention separately. Under the stronger almost-sure calibration targets, wrong decision **or abstention** has probability below 0.05. There is no 5% guarantee conditional on passing a rare gate. The budgets assume the external physical bounds themselves hold. Uncertainty in those bounds needs separate accounting.

## Equal-budget controls and failures

Minimize n₀ + ∑ nⱼ + 2m over the stated 0.001 slack and ceiling grid with fixed confidence exponents. The gap decreases with both parameters, justifying the early exits. The comparison column uses exactly the same design and gate family, with equal nonvacuum stratum counts set by the worst target and separately optimized r and B. These are restricted grid minima. They exclude hardware layout calibration, shot-duration differences, overheads and the cost of obtaining trustworthy drift and preparation bounds.

| Stress scenario | Equal nonvacuum counts, total | Targeted calibration | Science + references | Targeted total |
|---|---:|---:|---:|---:|
| Fixed assignment | Abstain | — | — | — |
| Layout reflection | 919,481 | 127,473 | 41,466 | 168,939 |
| Cyclic shifts | 122,134 | 41,037 | 16,832 | 57,869 |

The stress parameters are e = 0.005, h = 0.01, science error 0.005, d = 0.01 and t = 0.002 for routed plans. Under the larger drift of Phase XVII only the cyclic design separates at 226,198 total. With 5% routing error both routed plans abstain. For comparison, simply repeating 32,000 shots per physical word plus the earlier cyclic stress test costs 8,195,762 shots. That historical rate was never a calibration minimum. The equal-count column is the more informative comparator. At zero transfer error a fixed assignment does separate in this model at 414,248 total.

## Checks and boundaries

Run `python -m core.calibration | diff core/calibration.json -` from the repository root with Python 3.12. All decisions use integers or fractions and no random seed. The replay verifies orbit partitions, consistency with the previous maxima, exponents, minimum counts at each selected tolerance, score budgets, deterministic pass and rejection examples and failed calibration. To obtain the full schedule for a preselected case, call `solve(case, floor, caps)` with the original fraction-valued case from `phase17.robust.run()` and the floor and method-specific targets in the replay. Schedule values are trial count and threshold numerator over 2,000. The decision function checks totals, not the underlying chronology, uniform draws or device eligibility.

Related approaches include [model-free readout mitigation](https://arxiv.org/abs/2012.09738) and [symmetrization](https://arxiv.org/abs/2301.07233). This exercise targets a worst-case binary decision with explicit false-vacuum and resource budgets. No priority claim. [Pasqal's Fresnel documentation](https://docs.pasqal.com/cloud/fresnel-job/) distinguishes pre-calibrated layouts from custom layouts needing calibration. Neither that documentation nor the IBM data establishes physical orbit sampling, arbitrary basis preparation or independent error bounds on the intended register. The next measurement must test those prerequisites before choosing a plan.
