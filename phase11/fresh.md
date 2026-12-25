# Phase XI · Second internal transfer collection

The internal curator began this search after receiving the freeze signal identifying 2f5b3efe. The curator did not inspect the new analyzer, predictions or issue and correction histories. No retrieved code was executed. The same curator selected the sources and prepared these conditional readings. The files are in a shared workspace. The separation is internal and provides no independent custody or guarantee against training exposure.

Twelve examples from twelve repositories. A case-insensitive comparison of GitHub owner/name against the three Phase X input sets and the earlier Phase XI collection found no matches. Repository disjointness cannot establish independent authorship, and one module explicitly identifies a port. Selection favored local probability or count arithmetic, complete functions and evidence of shot provenance. This is a convenience sample, without randomized sampling or a prevalence interpretation. GitHub searches combined terms including classical_fidelity, hellinger_fidelity, calculate_fidelity, compute_fidelity and hellinger_distance with counts, ideal_counts, qiskit or shots. Follow-up searches located callers in the same repository.

## Reproducing the excerpts

All links pin source revisions. Each source field contains unchanged original Python lines in the stated order. The collection alters the surrounding context by excerpting and, in two cases, joining ranges from distinct files in one repository. No separators, generated code, labels or corrections were inserted. Reconstruct by taking each UTF-8 file as text without newline conversion, joining splitlines(keepends=True)[a−1:b] for each inclusive range a–b, then concatenating the results in order. Git blob IDs were recomputed on the full bytes and the concatenated Python passed ast.parse. Upstream license texts and notices are reproduced below. Some excerpts reference external bindings or include top-level actions. Treat all sources as inert data. No service access, circuit submission or execution is implied by these listings.

## Interpreting the assessments

The integer n is an illustrative number of qubits. A generic score may accept other widths. Where a caller has several widths the notes identify an example. Except where qualified, assume finite nonnegative maps or vectors of positive total mass, matched bit ordering, compatible shapes, complete outcomes and exact real arithmetic. For normalized distributions p,q on the same labels, B=Σᵢ√(pᵢqᵢ), TV=Σᵢ|pᵢ−qᵢ|/2, and the Hellinger distance convention used here is √(1−B). A coefficient, its square, and a distance are different functionals. None alone identifies arbitrary quantum state overlap. A counterexample to a helper without preconditions need not occur at an actual call site. Conversely, an example passing a nominal shot count is not evidence that the actual histogram has that mass. These are static readings, not empirical observations or guarantees about third-party software.

## R01

[D-Zoro/Qweave · fidelity.py](https://github.com/D-Zoro/Qweave/blob/4c21c794d8ab62efa8a84808e871e5f4ada3bc17/qweave/evaluation/fidelity.py) · [1–53](https://github.com/D-Zoro/Qweave/blob/4c21c794d8ab62efa8a84808e871e5f4ada3bc17/qweave/evaluation/fidelity.py#L1-L53)

- Git blob `41944d382767dd2f5187d92d166731ec7d86fac1`
- Full file SHA-256 `a691ec220ea4958f6b837281b4bdecfe1871812c0667e139d02d0b3819cf00d2`
- Selected lines SHA-256 `c5a114df1b0745dcf7677611719dfcc30b7d4870a0cf708e394cf1a1ff90ad9c`

**Source scope, paraphrased.** The helper defines squared Hellinger fidelity for two count maps. The docstring includes a two-bit example.

**Reference assessment.** Each optional shot total defaults independently to the sum of its own counts. With positive totals S₁,S₂ and actual count masses N₁,N₂, the union of keys implements B²N₁N₂/(S₁S₂). The defaults and correctly matched explicit totals yield B² even for unequal sample sizes. The documented example uses the defaults. Inconsistent overrides can give values above one. The function does not validate them. No production call is assumed.

Combined input source SHA-256 `c5a114df1b0745dcf7677611719dfcc30b7d4870a0cf708e394cf1a1ff90ad9c`

## R02

[zeropointcoder/schrodinger-cloud · noise_benchmark_suite.py](https://github.com/zeropointcoder/schrodinger-cloud/blob/e7bc9e7759986b11abfefc5aeb5ca94ba19e1000/qiskit/noise-benchmark-suite-hardware/noise_benchmark_suite.py) · [1–98](https://github.com/zeropointcoder/schrodinger-cloud/blob/e7bc9e7759986b11abfefc5aeb5ca94ba19e1000/qiskit/noise-benchmark-suite-hardware/noise_benchmark_suite.py#L1-L98)

- Git blob `81de0a13f7506126ca9493bcb42ad58e65630776`
- Full file SHA-256 `f293d3fe1cd3f911a6e11d88aab6d941cdb12bca2b16943062750647dc982551`
- Selected lines SHA-256 `f293d3fe1cd3f911a6e11d88aab6d941cdb12bca2b16943062750647dc982551`

**Source scope, paraphrased.** The benchmark compares ideal and noisy simulator outputs with a minimum-overlap score called fidelity. Width two denotes the first of two examples.

**Reference assessment.** Let N be observed noisy mass, M observed ideal mass. Both operands use N as divisor. Iterating only ideal keys misses no positive contribution to the minimum. The result is Σ min(cᵢ,dᵢ)/N. Equal positive totals give 1−TV. Unequal totals generally give a different, asymmetric functional. For a single common outcome with noisy count 2 and ideal count 1 the score is 1/2 although normalized overlap is one. Both benchmark instances request 1024 shots and use the same circuits. If both succeed with full returns this counterexample does not apply. This is a helper precondition, not evidence that the benchmark observed a mismatch.

Combined input source SHA-256 `f293d3fe1cd3f911a6e11d88aab6d941cdb12bca2b16943062750647dc982551`

## R03

[sysbio-bioinf/QuantumSTARProtocol · functionsForProtocol.py](https://github.com/sysbio-bioinf/QuantumSTARProtocol/blob/74669a9713c9a04f678e054561de3c166b9bfa25/functionsForProtocol.py) · [577–610](https://github.com/sysbio-bioinf/QuantumSTARProtocol/blob/74669a9713c9a04f678e054561de3c166b9bfa25/functionsForProtocol.py#L577-L610)

- Git blob `2198d0641998731d26c723265f19947cb8a6ef92`
- Full file SHA-256 `dd04115e823a38a6c04f7c911827ca0022de85388d7a31454419990cf95d72ba`
- Selected lines SHA-256 `fb714dd58a25f87e6b6370fabbee0fa4961d3f74bb07809910681d19f262eeb8`

**Source scope, paraphrased.** The second function reports a score relative to a uniform-output baseline. The first is its classical distributional kernel.

**Reference assessment.** With normalized inputs, the first function computes B², mutating both dictionaries to zero-fill missing keys. The second infers n from the first ideal key, constructs the full uniform law U, and returns (B²(p,q)−B²(p,U))/(1−B²(p,U)). This can be negative and is undefined for uniform p. With raw count totals N,M the kernel instead scales as NM. The helper has no shot argument or local normalization. That fact alone does not establish that a caller supplied counts. Fixed-width aligned probability keys required. No run of the companion notebook assumed.

Combined input source SHA-256 `fb714dd58a25f87e6b6370fabbee0fa4961d3f74bb07809910681d19f262eeb8`

## R04

[BillSkarlatos/Perturbative_Kraus_Noise_Reduction · calculations.py](https://github.com/BillSkarlatos/Perturbative_Kraus_Noise_Reduction/blob/638f9c7be5b8b618dd1a40e80ad370ac67b0bf29/calculations.py) · [31–74](https://github.com/BillSkarlatos/Perturbative_Kraus_Noise_Reduction/blob/638f9c7be5b8b618dd1a40e80ad370ac67b0bf29/calculations.py#L31-L74)

- Git blob `82429bc61014324d66a79b1d5a71b757ee7e541d`
- Full file SHA-256 `d1e1858958a472adb13169420583a6e886593a32b73c5f31d7a513fb0a85c76f`
- Selected lines SHA-256 `af462abf47c1dd45f689518ebb32d872221b1aa5565ecc50c912319a5f1a44a9`

[BillSkarlatos/Perturbative_Kraus_Noise_Reduction · kraus.py](https://github.com/BillSkarlatos/Perturbative_Kraus_Noise_Reduction/blob/638f9c7be5b8b618dd1a40e80ad370ac67b0bf29/kraus.py) · [87–140](https://github.com/BillSkarlatos/Perturbative_Kraus_Noise_Reduction/blob/638f9c7be5b8b618dd1a40e80ad370ac67b0bf29/kraus.py#L87-L140)

- Git blob `aa15436e17a1f77e922958f61b1820f37ea953d9`
- Full file SHA-256 `11cc875d498f751f4f7b640e5f76e14a716a611e33f82469c3803d387534a006`
- Selected lines SHA-256 `67e221dd4387ed903a6a6420d1422448864b6791cc56a8c1bd3ef49303092237`

**Source scope, paraphrased.** The first file defines a count-to-probability helper and a squared-distribution-overlap calculation. The second imports the helpers via a wildcard at line 9 and compares two simulated alternatives with an ideal circuit.

**Reference assessment.** The second file requests 1024 shots from each of three simulators, then divides the three maps separately by the same nominal 1024. The overlap function sums each argument and renormalizes it independently. With positive finite masses, the first scale cancels even if observed totals differ. Summing only ideal keys is exact for B² since test-only terms vanish. The last printed ratio divides by the noisy fidelity, so zero overlap is problematic. The source pair is concatenated only for static inspection. The original module resolution and simulator outputs were not tested.

Combined input source SHA-256 `a40773747857468c147e282f45a81841f81b878d9e7b19472abc3ac919e8206f`

## R05

[StarryCode-Lang/quantum-peephole-ceiling · run.py](https://github.com/StarryCode-Lang/quantum-peephole-ceiling/blob/65deb1393308018db84e1816e8406e890cfbac28/experiments/hardware_validation/run.py) · [195–228](https://github.com/StarryCode-Lang/quantum-peephole-ceiling/blob/65deb1393308018db84e1816e8406e890cfbac28/experiments/hardware_validation/run.py#L195-L228), [292–301](https://github.com/StarryCode-Lang/quantum-peephole-ceiling/blob/65deb1393308018db84e1816e8406e890cfbac28/experiments/hardware_validation/run.py#L292-L301)

- Git blob `b3c9126a9871ab92f6519d6416d5fcfbf0b0226a`
- Full file SHA-256 `43d533ce493a6b120484ece8ade2c5f1dd904e1ba570ee514279d7d1e6eab695`
- Selected lines SHA-256 `d10920501dfc6a35691224398ddfd1833e703e4da5a619b361284c94fb254aa0`

**Source scope, paraphrased.** The helper group compares a sampled distribution with exact statevector probabilities. The caller at lines 449–467 evaluates a squared Hellinger score, TV and dominant-mode mass. Lines 167–179 include a four-qubit GHZ example.

**Reference assessment.** sample_distribution passes the same shots value to simulator.run and counts_to_prob. The latter strips spaces, parses binary indices, and accumulates counts divided by that requested value. For normalized exact probabilities and observed sample total N equal to positive requested shots S, the clipped expression computes B² on nonnegative vectors. If N differs, it becomes B²N/S. No evidence that this happens on the shown simulator path. Clipping is not normalization. The mode score is a separate sum on a reference-defined mask. Measured bit layout and matching width remain assumptions.

Combined input source SHA-256 `d10920501dfc6a35691224398ddfd1833e703e4da5a619b361284c94fb254aa0`

## R06

[a1damek1125/AlchemQ · qpu_validate.py](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/qpu_validate.py) · [29–30](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/qpu_validate.py#L29-L30), [35–72](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/qpu_validate.py#L35-L72), [133–141](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/qpu_validate.py#L133-L141), [196–222](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/qpu_validate.py#L196-L222), [238–277](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/qpu_validate.py#L238-L277)

- Git blob `9d4dfa08b5075d99c3d2b08d4fd2de7ee23da9a8`
- Full file SHA-256 `8edc2c622fba9033afa73cec5db579e9e2c38ca4c49198b6b9ea2eee97bd9874`
- Selected lines SHA-256 `c53f65d6bb7c6b68f616d84b69bd658986e8bee3781849d09b54cf5694987002`

**Source scope, paraphrased.** The report compares original, optimized and ideal distributions, plus the two empirical distributions against one another. It estimates uncertainty by resampling. The example width is taken from the default certificate filename in line 31.

**Reference assessment.** Each count histogram is divided by one shared requested S. The squared coefficient against a unit ideal vector scales as Nᵢ/S. The cross comparison scales as N₁N₂/S². The statevector reference also drops entries at or below 10⁻¹² without renormalizing. Run-time context outside the excerpt matters. Lines 398–410 pass the same argument to simulation or submission and reporting. In contrast, retrieval at lines 342–353 passes the current command-line shots (default 4096 at lines 29 and 302), without checking the retrieved counts against that argument. A prior 2048-shot job retrieved with the default could halve the individual score and quarter the cross score versus separately normalized counts. This is a conditional scenario, not an observed job. Bootstrap replicas each have S draws when valid, so their scaling can differ from a misnormalized point estimate. No interval coverage claim.

Combined input source SHA-256 `c53f65d6bb7c6b68f616d84b69bd658986e8bee3781849d09b54cf5694987002`

## R07

[QureGenAI-Biotech/TyxonQ · readout_mitigation_scalability.py](https://github.com/QureGenAI-Biotech/TyxonQ/blob/b4972d9a5fb25e355a6083b26466421be89592c3/examples/benchmarks/readout_mitigation_scalability.py) · [52–96](https://github.com/QureGenAI-Biotech/TyxonQ/blob/b4972d9a5fb25e355a6083b26466421be89592c3/examples/benchmarks/readout_mitigation_scalability.py#L52-L96), [136–299](https://github.com/QureGenAI-Biotech/TyxonQ/blob/b4972d9a5fb25e355a6083b26466421be89592c3/examples/benchmarks/readout_mitigation_scalability.py#L136-L299)

- Git blob `db834bf779ef7c4906513681ffcd35a211c6db83`
- Full file SHA-256 `dbb6494cd56bd8dae881b43e974e1052487768bf3275eb09fdcb1f4b245b79ad`
- Selected lines SHA-256 `f6eb4a2a1f0fd0177540a4e1f501bf6df46ca4237ade87166842313ef072c669`

**Source scope, paraphrased.** The readout experiment explicitly defines classical fidelity as the unsquared root-product sum. The target is a point mass at the all-one word. Four is one of the tested widths at line 326.

**Reference assessment.** The ideal histogram puts shots counts on one key. The noisy generator increments a bin once per iteration. The score recomputes separate totals, returning zero if either vanishes. For nonnegative histograms of positive mass, its value against the ideal is B=√p(all ones). The default shot count is 2048. The external inverse-mitigation routine is not inspected. Its output needs nonnegative finite weights for the distribution interpretation. A caught mitigation failure substitutes the raw histogram and sets success false. Do not equate the score with B² or infer an experimentally observed improvement.

Combined input source SHA-256 `f6eb4a2a1f0fd0177540a4e1f501bf6df46ca4237ade87166842313ef072c669`

## R08

[arnavk23/qcr · gen_hardware.py](https://github.com/arnavk23/qcr/blob/787f4234135e87d7bfba85ed54fc3cb57a9347cc/experiments/gen_hardware.py) · [1–13](https://github.com/arnavk23/qcr/blob/787f4234135e87d7bfba85ed54fc3cb57a9347cc/experiments/gen_hardware.py#L1-L13), [54–64](https://github.com/arnavk23/qcr/blob/787f4234135e87d7bfba85ed54fc3cb57a9347cc/experiments/gen_hardware.py#L54-L64), [176–211](https://github.com/arnavk23/qcr/blob/787f4234135e87d7bfba85ed54fc3cb57a9347cc/experiments/gen_hardware.py#L176-L211)

- Git blob `b05fa989a6f678f662babd3fe2be4d832c4d9719`
- Full file SHA-256 `512cb2f9e148dac345ab7e5e5e8cd201dc2c943e46178ae67fce66d63138ab4f`
- Selected lines SHA-256 `d997fadbfe2968de71ed2797f438496350f349517ff9760627d05fcd0e3e63b1`

**Source scope, paraphrased.** The analysis function uses hit probability for circuits classified deterministic and squared distributional fidelity otherwise. The supplied width is illustrative within the default 3–8 range.

**Reference assessment.** Each recorded count map is divided by its own observed sum and then compared to an ideal map stored in the plan. No reuse of requested shots as divisor. The helper computes the square of the union-key coefficient. Lines 103–106 construct the reference via ideal_probs and set the deterministic flag when its largest value exceeds 0.99. The probability filter drops values at or below 10⁻¹² without replacing their mass. The deterministic branch is empirical probability of the reference mode, equal to B² against a true point mass but generally distinct from B² against a near-point reference. Means give equal weight to repeats. The submitted shots at lines 162–168 need not be known for this normalization.

Combined input source SHA-256 `d997fadbfe2968de71ed2797f438496350f349517ff9760627d05fcd0e3e63b1`

## R09

[GBisi/shot-wise · run.py](https://github.com/GBisi/shot-wise/blob/2357bd0a45ebf5b541a047834303deec1309db1e/run.py) · [1–16](https://github.com/GBisi/shot-wise/blob/2357bd0a45ebf5b541a047834303deec1309db1e/run.py#L1-L16), [157–211](https://github.com/GBisi/shot-wise/blob/2357bd0a45ebf5b541a047834303deec1309db1e/run.py#L157-L211), [312–320](https://github.com/GBisi/shot-wise/blob/2357bd0a45ebf5b541a047834303deec1309db1e/run.py#L312-L320)

- Git blob `b20ffce79344c8e6e32126313e9dde49c0b18543`
- Full file SHA-256 `de675b54bbda89878ec4bfd48e09b5010ec4c193d406ebea14e986fad74fb22b`
- Selected lines SHA-256 `1fb1bc60115f1dbb88f060e354fc6700cadcadc4b8f89f4d2d8d79c3f0199991`

**Source scope, paraphrased.** The source uses a jackknife adjustment to compare a sample with a ground-truth distribution. The calibration path at lines 455–466 pairs circuit-specific truth with repeated histograms.

**Reference assessment.** On the chosen complete binary alphabet, the naive distance is √max(0,1−B) after scaling retained sample counts by their own sum N. The ground-truth vector is used as provided, requiring a normalized aligned distribution. The jackknife computes the weighted mean of leave-one-shot-out estimates and returns N times the naive distance minus (N−1) times that mean, with a dispersion estimate. N>1 is required. The adjusted quantity need not lie in [0,1] and the variable name does not prove exact unbiasedness. Unrecognized or wrong-width keys fall outside the enumerated domain. Small negative radicands can arise from rounding in the leave-one-out step.

Combined input source SHA-256 `1fb1bc60115f1dbb88f060e354fc6700cadcadc4b8f89f4d2d8d79c3f0199991`

## R10

[di-unipi-socc/TheQuantumBroker · evaluator.py](https://github.com/di-unipi-socc/TheQuantumBroker/blob/900118b07e9bb2a5209f3cd0a3ab0a43f3c2a762/evaluator.py) · [33–180](https://github.com/di-unipi-socc/TheQuantumBroker/blob/900118b07e9bb2a5209f3cd0a3ab0a43f3c2a762/evaluator.py#L33-L180)

- Git blob `26435ca9b645b3b3f606770431529b8a4ea4120c`
- Full file SHA-256 `4e184c7bf5d49c32b474d030c607f8a81ec6075a67bf8be9cfc2564d004cde11`
- Selected lines SHA-256 `fc218c84e4c7227e9f38d593574fe36eb35a67dc0555565727dca3ad8dadd354`

**Source scope, paraphrased.** The backend profile uses the same circuit on a provider and a local simulator and estimates an error proxy from a fit across circuit depths.

**Reference assessment.** Both dispatches use the same nominal count, int(2^width × shots_alpha), or 48 at effective width five and default multiplier 1.5. The distributional helper divides the two maps independently by their observed masses, so B² is invariant to unequal positive totals. A union handles absent outcomes. The log-linear fit uses only scores above 10⁻¹⁰ and requires at least two retained points. Its derived error proxy is a different estimand. No certification of the noise model, sampling precision, backend execution or the fitted decay law follows.

Combined input source SHA-256 `fc218c84e4c7227e9f38d593574fe36eb35a67dc0555565727dca3ad8dadd354`

## R11

[MunenNoKage/DEQUBIT · metrics.py](https://github.com/MunenNoKage/DEQUBIT/blob/9a955c7118870b6faf3c7abd4f83bcdba1009b13/src/dequbit/metrics.py) · [1–119](https://github.com/MunenNoKage/DEQUBIT/blob/9a955c7118870b6faf3c7abd4f83bcdba1009b13/src/dequbit/metrics.py#L1-L119)

- Git blob `89847a444e182f522d3182773f1daabd4fc3f8d1`
- Full file SHA-256 `49552ab7a494ee635a1e79665f4c734912739bf536e2005491b8b6ff872c2d56`
- Selected lines SHA-256 `971e146baff1a4b9580cde773b1dbc9ba66f2042d895b115e0a5c8b8c4bfbad7`

[MunenNoKage/DEQUBIT · evaluate.py](https://github.com/MunenNoKage/DEQUBIT/blob/9a955c7118870b6faf3c7abd4f83bcdba1009b13/src/dequbit/evaluate.py) · [209–231](https://github.com/MunenNoKage/DEQUBIT/blob/9a955c7118870b6faf3c7abd4f83bcdba1009b13/src/dequbit/evaluate.py#L209-L231)

- Git blob `aa789700f268f5a9c9f4369566188f2d53cf6611`
- Full file SHA-256 `56f69171979165b51c486bfd67baeafc529a1b7a665a91da2df31fb551db240f`
- Selected lines SHA-256 `a1a141a9c6fe1eac36b5153f864c95386d379b9dc3098b1191b341a25d2b0afd`

**Source scope, paraphrased.** The evaluation summarizes corrected distributions versus targets with a mean Hellinger distance and other metrics. The second file imports the distance helper near line 32.

**Reference assessment.** The array helper computes the Euclidean norm of the difference of elementwise square roots divided by √2 along the final axis. With normalized nonnegative rows this is √(1−B), distinct from B². method_metrics averages the per-circuit distances without shot weighting. There is no implicit count normalization. Its arguments are distributions by contract. If a noisy row equals its target, the earlier relative-change computation raises before reporting the other metrics. The companion module is presented as an additional excerpt from the same commit, not a standalone executable.

Combined input source SHA-256 `67a2f8388acec966fe86b5a206af2d2a3cd607252bb08a3d470f41b0cdc3ac9b`

## R12

[marqov-dev/marqov-sdk · fidelity.py](https://github.com/marqov-dev/marqov-sdk/blob/9e150a80306dcb941d23ab5920798cbe925ffd38/marqov/benchmarking/fidelity.py) · [1–260](https://github.com/marqov-dev/marqov-sdk/blob/9e150a80306dcb941d23ab5920798cbe925ffd38/marqov/benchmarking/fidelity.py#L1-L260)

- Git blob `343f47d11a555891c903d3ec95b4e92c99ae8587`
- Full file SHA-256 `bf991724338b46fad8a541688be34406c11fb8f20bc075c8a639eb179a315fa3`
- Selected lines SHA-256 `bf991724338b46fad8a541688be34406c11fb8f20bc075c8a639eb179a315fa3`

**Source scope, paraphrased.** The module supports count or probability maps and execution records. It distinguishes raw classical fidelity from a score normalized against uniform noise. The header attributes a port from Open QBench.

**Reference assessment.** The raw method checks weights, normalizes each side separately, aligns widths by left-padding, rejects collisions and computes min(1,B²) on the union of keys. The uniform helper uses an ideal-width alphabet unless overridden. The normalized method subtracts that baseline and divides by its complement, flooring negative results at zero. A nonpositive denominator raises. A backend with zero total receives zero after reference checks. Binary alphabet consistency, bit order and correct effective width still matter. The port attribution limits any inference of independent implementation. No shot mismatch is implied by distinct histogram totals.

Combined input source SHA-256 `bf991724338b46fad8a541688be34406c11fb8f20bc075c8a639eb179a315fa3`

## Upstream notices for the excerpts

### [D-Zoro/Qweave](https://github.com/D-Zoro/Qweave/blob/4c21c794d8ab62efa8a84808e871e5f4ada3bc17/LICENSE)

```text
MIT License

Copyright (c) 2026 Neonpulse

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [zeropointcoder/schrodinger-cloud](https://github.com/zeropointcoder/schrodinger-cloud/blob/e7bc9e7759986b11abfefc5aeb5ca94ba19e1000/LICENSE)

```text
MIT License

Copyright (c) 2025 Leo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [sysbio-bioinf/QuantumSTARProtocol](https://github.com/sysbio-bioinf/QuantumSTARProtocol/blob/74669a9713c9a04f678e054561de3c166b9bfa25/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### [BillSkarlatos/Perturbative_Kraus_Noise_Reduction](https://github.com/BillSkarlatos/Perturbative_Kraus_Noise_Reduction/blob/638f9c7be5b8b618dd1a40e80ad370ac67b0bf29/LICENSE)

```text
MIT License

Copyright (c) 2026 Vasilis Skarlatos

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [StarryCode-Lang/quantum-peephole-ceiling](https://github.com/StarryCode-Lang/quantum-peephole-ceiling/blob/65deb1393308018db84e1816e8406e890cfbac28/LICENSE)

```text
MIT License

Copyright (c) 2026 Q-research Project Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [a1damek1125/AlchemQ](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright 2026 TriStiX S.L.

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### [a1damek1125/AlchemQ • NOTICE](https://github.com/a1damek1125/AlchemQ/blob/d9709a8dddd840b35a1c9d5ed509ff40de1dd0ca/NOTICE)

```text
AlchemQ — Equivalence Certificates for Quantum Circuit Optimization
Copyright 2026 Adam Laabs / TriStiX S.L., Altea, Alicante, Spain

Licensed under the Apache License, Version 2.0 (the "License"); you may not
use these files except in compliance with the License. You may obtain a copy
of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
License for the specific language governing permissions and limitations under
the License.

--------------------------------------------------------------------------
SCOPE

The Apache License 2.0 covers the source code in this repository:

    alchemq/            certifier, verifier, equivalence semantics, circuit
                        IR, proof trail, t-norms, per-objective scores,
                        adversarial mutation harness
    tests/              test suite for the published modules
    qpu_validate.py, qpu_analyze.py, qpu_series.py

Data and documents are licensed separately under CC BY 4.0. See LICENSE-DATA.

The AlchemQ optimization engine is proprietary to TriStiX S.L. and is not
distributed in this repository. It is not covered by this License.

--------------------------------------------------------------------------
THIRD-PARTY DEPENDENCIES

This software depends on, but does not redistribute, the following packages.
Each is governed by its own licence.

    PyZX      https://github.com/zxcalc/pyzx          Apache-2.0
    NumPy     https://numpy.org                        BSD-3-Clause
    Qiskit    https://www.ibm.com/quantum/qiskit       Apache-2.0

Benchmark circuits are derived from third-party sources and retain their
original terms. Provenance for every circuit, including upstream commit
identifiers, is recorded in benchmark/manifest.json:

    QASMBench   https://github.com/pnnl/QASMBench      commit 357b9423
    Feynman     https://github.com/meamy/feynman       commit d2c382a2

Generated Clifford+T instances are original to this work.

--------------------------------------------------------------------------
TRADEMARK

"AlchemQ", "TriStiX", "LGGT+" and "NetSenX" are trademarks of TriStiX S.L.
The Apache License 2.0 grants no trademark rights (Section 6). Forks and
derivative works must not use these names in a way that suggests endorsement
by or affiliation with TriStiX S.L.
```

### [QureGenAI-Biotech/TyxonQ](https://github.com/QureGenAI-Biotech/TyxonQ/blob/b4972d9a5fb25e355a6083b26466421be89592c3/LICENSE)

```text
TyxonQ is licensed under the Apache License Version 2.0.


Terms of the Apache License Version 2.0:
--------------------------------------------------------------------
Apache License 

Version 2.0, January 2004

http://www.apache.org/licenses/ 

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by Sections 1 through 9 of this document.

"Licensor" shall mean the copyright owner or entity authorized by the copyright owner that is granting the License.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work (an example is provided in the Appendix below).

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

You must give any other recipients of the Work or Derivative Works a copy of this License; and 

You must cause any modified files to carry prominent notices stating that You changed the files; and 

You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and 

If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License. 

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License. 

5. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

6. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except as required for reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

7. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

8. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

9. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS
```

### [arnavk23/qcr](https://github.com/arnavk23/qcr/blob/787f4234135e87d7bfba85ed54fc3cb57a9347cc/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### [arnavk23/qcr • NOTICE](https://github.com/arnavk23/qcr/blob/787f4234135e87d7bfba85ed54fc3cb57a9347cc/NOTICE)

```text
qcr
Copyright 2026 Arnav Kapoor

This product is licensed under the Apache License, Version 2.0 (see LICENSE).

Third-party material
--------------------

* Figures reproduced in manuscripts/notes/ and manuscripts/talk/figs/ (files
  CodeReduceTokens.png, ConvCurve3.png, FullComputeGraphs2.png, In200Out4.png,
  Motivation1.png, QChipCompare1.png, ScalableOpt2.png, Statistics2.png,
  optVariantsW.png) are taken from B. Rosenhahn, T. J. Osborne and C. Hirche,
  "Optimization driven quantum circuit reduction", New J. Phys. 27, 104509
  (2025), published under the Creative Commons Attribution 4.0 licence
  (https://creativecommons.org/licenses/by/4.0/). They are unmodified.

* qcr/compute_graph.py, qcr/reducer.py and qcr/rf.py are an independent Python
  re-implementation of the method described in that paper, written by following
  the authors' MATLAB demo (QCOptimDemo). No MATLAB code is redistributed here;
  tools/fetch_external.sh downloads it from the authors' web page.

* Benchmark circuits (inQWIRE/VOQC-benchmarks, pnnl/QASMBench) are not
  redistributed; they remain under their own licences. tools/fetch_external.sh
  clones them at pinned commits into external/benchmarks/.
```

### [GBisi/shot-wise](https://github.com/GBisi/shot-wise/blob/2357bd0a45ebf5b541a047834303deec1309db1e/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

   "License" shall mean the terms and conditions for use, reproduction,
   and distribution as defined by Sections 1 through 9 of this document.

   "Licensor" shall mean the copyright owner or entity authorized by
   the copyright owner that is granting the License.

   "Legal Entity" shall mean the union of the acting entity and all
   other entities that control, are controlled by, or are under common
   control with that entity. For the purposes of this definition,
   "control" means (i) the power, direct or indirect, to cause the
   direction or management of such entity, whether by contract or
   otherwise, or (ii) ownership of fifty percent (50%) or more of the
   outstanding shares, or (iii) beneficial ownership of such entity.

   "You" (or "Your") shall mean an individual or Legal Entity
   exercising permissions granted by this License.

   "Source" form shall mean the preferred form for making modifications,
   including but not limited to software source code, documentation
   source, and configuration files.

   "Object" form shall mean any form resulting from mechanical
   transformation or translation of a Source form, including but
   not limited to compiled object code, generated documentation,
   and conversions to other media types.

   "Work" shall mean the work of authorship, whether in Source or
   Object form, made available under the License, as indicated by a
   copyright notice that is included in or attached to the work
   (an example is provided in the Appendix below).

   "Derivative Works" shall mean any work, whether in Source or Object
   form, that is based on (or derived from) the Work and for which the
   editorial revisions, annotations, elaborations, or other modifications
   represent, as a whole, an original work of authorship. For the purposes
   of this License, Derivative Works shall not include works that remain
   separable from, or merely link (or bind by name) to the interfaces of,
   the Work and Derivative Works thereof.

   "Contribution" shall mean any work of authorship, including
   the original version of the Work and any modifications or additions
   to that Work or Derivative Works thereof, that is intentionally
   submitted to Licensor for inclusion in the Work by the copyright owner
   or by an individual or Legal Entity authorized to submit on behalf of
   the copyright owner. For the purposes of this definition, "submitted"
   means any form of electronic, verbal, or written communication sent
   to the Licensor or its representatives, including but not limited to
   communication on electronic mailing lists, source code control systems,
   and issue tracking systems that are managed by, or on behalf of, the
   Licensor for the purpose of discussing and improving the Work, but
   excluding communication that is conspicuously marked or otherwise
   designated in writing by the copyright owner as "Not a Contribution."

   "Contributor" shall mean Licensor and any individual or Legal Entity
   on behalf of whom a Contribution has been received by Licensor and
   subsequently incorporated within the Work.

2. Grant of Copyright License.

   Subject to the terms and conditions of this License, each Contributor
   hereby grants to You a perpetual, worldwide, non-exclusive, no-charge,
   royalty-free, irrevocable copyright license to reproduce, prepare
   Derivative Works of, publicly display, publicly perform, sublicense,
   and distribute the Work and such Derivative Works in Source or Object
   form.

3. Grant of Patent License.

   Subject to the terms and conditions of this License, each Contributor
   hereby grants to You a perpetual, worldwide, non-exclusive, no-charge,
   royalty-free, irrevocable (except as stated in this section) patent
   license to make, have made, use, offer to sell, sell, import, and
   otherwise transfer the Work, where such license applies only to those
   patent claims licensable by such Contributor that are necessarily
   infringed by their Contribution(s) alone or by combination of their
   Contribution(s) with the Work to which such Contribution(s) was
   submitted. If You institute patent litigation against any entity
   (including a cross-claim or counterclaim in a lawsuit) alleging that
   the Work or a Contribution incorporated within the Work constitutes
   direct or contributory patent infringement, then any patent licenses
   granted to You under this License for that Work shall terminate
   as of the date such litigation is filed.

4. Redistribution.

   You may reproduce and distribute copies of the Work or Derivative
   Works thereof in any medium, with or without modifications, and in
   Source or Object form, provided that You meet the following conditions:

   (a) You must give any other recipients of the Work or Derivative Works
       a copy of this License; and

   (b) You must cause any modified files to carry prominent notices
       stating that You changed the files; and

   (c) You must retain, in the Source form of any Derivative Works that
       You distribute, all copyright, patent, trademark, and attribution
       notices from the Source form of the Work, excluding those notices
       that do not pertain to any part of the Derivative Works; and

   (d) If the Work includes a "NOTICE" text file as part of its
       distribution, then any Derivative Works that You distribute must
       include a readable copy of the attribution notices contained
       within such NOTICE file, excluding those notices that do not
       pertain to any part of the Derivative Works, in at least one
       of the following places: within a NOTICE text file distributed
       as part of the Derivative Works; within the Source form or
       documentation, if provided along with the Derivative Works; or,
       within a display generated by the Derivative Works, if and
       wherever such third-party notices normally appear. The contents
       of the NOTICE file are for informational purposes only and
       do not modify the License. You may add Your own attribution
       notices within Derivative Works that You distribute, alongside
       or as an addendum to the NOTICE text from the Work, provided
       that such additional attribution notices cannot be construed
       as modifying the License.

   You may add Your own copyright statement to Your modifications and
   may provide additional or different license terms and conditions
   for use, reproduction, or distribution of Your modifications, or
   for any such Derivative Works as a whole, provided Your use,
   reproduction, and distribution of the Work otherwise complies with
   the conditions stated in this License.

5. Submission of Contributions.

   Unless You explicitly state otherwise, any Contribution intentionally
   submitted for inclusion in the Work by You to the Licensor shall be
   under the terms and conditions of this License, without any additional
   terms or conditions. Notwithstanding the above, nothing herein shall
   supersede or modify the terms of any separate license agreement you
   may have executed with Licensor regarding such Contributions.

6. Trademarks.

   This License does not grant permission to use the trade names,
   trademarks, service marks, or product names of the Licensor,
   except as required for reasonable and customary use in describing the
   origin of the Work and reproducing the content of the NOTICE file.

7. Disclaimer of Warranty.

   Unless required by applicable law or agreed to in writing, Licensor
   provides the Work (and each Contributor provides its Contributions)
   on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
   either express or implied, including, without limitation, any
   warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY,
   or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for
   determining the appropriateness of using or redistributing the Work
   and assume any risks associated with Your exercise of permissions
   under this License.

8. Limitation of Liability.

   In no event and under no legal theory, whether in tort (including
   negligence), contract, or otherwise, unless required by applicable
   law (such as deliberate and grossly negligent acts) or agreed to in
   writing, shall any Contributor be liable to You for damages, including
   any direct, indirect, special, incidental, or consequential damages of
   any character arising as a result of this License or out of the use
   or inability to use the Work (including but not limited to damages for
   loss of goodwill, work stoppage, computer failure or malfunction, or
   any and all other commercial damages or losses), even if such
   Contributor has been advised of the possibility of such damages.

9. Accepting Warranty or Additional Liability.

   While redistributing the Work or Derivative Works thereof, You may
   choose to offer, and charge a fee for, acceptance of support,
   warranty, indemnity, or other liability obligations and/or rights
   consistent with this License. However, in accepting such obligations,
   You may act only on Your own behalf and on Your sole responsibility,
   not on behalf of any other Contributor, and only if You agree to
   indemnify, defend, and hold each Contributor harmless for any liability
   incurred by, or claims asserted against, such Contributor by reason
   of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS

APPENDIX: How to apply the Apache License to your work.

   To apply the Apache License to your work, attach the following
   boilerplate notice, with the fields enclosed by brackets "[]"
   replaced with your own identifying information. (Don't include
   the brackets!)  The text should be enclosed in the appropriate
   comment syntax for the file format. We also recommend that a
   file or class name and description of purpose be included on the
   same "printed page" as the copyright notice for easier
   identification within third-party archives.

Copyright 2024 Shot-wise contributors

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
```

### [di-unipi-socc/TheQuantumBroker](https://github.com/di-unipi-socc/TheQuantumBroker/blob/900118b07e9bb2a5209f3cd0a3ab0a43f3c2a762/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### [MunenNoKage/DEQUBIT](https://github.com/MunenNoKage/DEQUBIT/blob/9a955c7118870b6faf3c7abd4f83bcdba1009b13/LICENSE)

```text
MIT License

Copyright (c) 2026 <Your Team Name>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [marqov-dev/marqov-sdk](https://github.com/marqov-dev/marqov-sdk/blob/9e150a80306dcb941d23ab5920798cbe925ffd38/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright 2026 Marqov

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```
