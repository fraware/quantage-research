# A continuous preparation and readout certificate

**Estimand.** The checkerboard projector of [Phase XI](../phase11/FILTER.md) on the state at a chosen cut after preparation and a quiet interval. Define this reference state by replacing the entire readout suffix by zeros **at fixed array length**, continuing the preparation phase and evaluating the resulting global spline up to the cut. This defines a physical density operator independent of the new phase. It includes the preparation tail and free evolution through the gap. It says nothing about fidelity at the last active command. The DFT and the cubic interpolation use future samples. Treating the actual state at the cut as phase-independent by fiat would leave a gap in the proof.

## Model and quantitative result

Use the Phase XI eight-site geometry, Hamiltonian, 1 ns sampling, 8 MHz non-EOM filter and terminal zero. Take P ≤ 100,000 ns of preparation including a final G ≥ 176 ns of zero amplitude and detuning. Start with zero detuning. Bound absolute commands by 13 and 48 rad/µs respectively. Use the existing readout unchanged at times 0 through N−1, N=4852, following the preparation at −P through −1. Its nonzero commands occupy 352 through 4671. Filter **once** at total length P+N plus the original padding. Multiply amplitude samples by their complex phase factors before global not-a-knot interpolation. The phase history is independent of the new phase through knot −1, unrestricted from 0 to 181 and equal to the selected phase from 182 onward. Draw this phase independently and uniformly over the nine choices conditional on input, preparation history and gain. Multiply the interpolated drive by the same real gain profile in both comparisons, bounded by 1.01 in magnitude before the cut and obeying the Phase XI static or affine specification after it. Use unitary dynamics throughout.

| G in ns | Additional absolute bias | Static total | Ramp total | Active time left under 6000 ns |
|---:|---:|---:|---:|---:|
| 204 | 0.006453 | 0.010670 | 0.020114 | 944 ns |
| 208 | 0.004280 | 0.008496 | 0.017941 | 940 ns |
| 240 | 0.000130 | 0.004346 | 0.013791 | 908 ns |
| 320 | 0.000000003689 | 0.004216155 | 0.013661053 | 828 ns |

All entries rounded upward. [Exact outward ceilings](memory.json) in units of 10⁻¹⁵. The 208 ns gap is sufficient under this bound. Failure of the bound at 204 ns proves no impossibility. No inheritance of Phase XI shot counts, no assumption of accurate state preparation, no dissipative or QPU certificate.

## Kernel and two spatial tails

Normalize each channel by its command bound. Write a=31250 ln 2. At padded length M the normalized inverse DFT kernel differs from the periodization of

    k(l) = √(π/a) exp(−π²l²/a)

only by omitted frequency terms. Indeed the Fourier coefficients of the periodic sum are exp(−a j²/M²)/M by Gaussian integration over the real line. The DFT keeps one representative per frequency, including only one Nyquist term if even. M < 110000. The sum of both omitted tails is bounded by 2 exp(−a/4) / [M(1−exp(−a/M))], since consecutive ratios beyond M/2 are at most exp(−a/M). Even after multiplying by 110000 commands this costs below η=10⁻⁶⁰ at each knot. Here 3.14 < π < 22/7 and 0.69 < ln 2 < 0.694 suffice.

Consequently k(l) ≤ exp(−l²/2200)/80. Its full mass is bounded by (1+√(2200π))/80 < 2 with room for η. For d≥1 let

    b(d) = 1 + 2200/(2d+1)
    T(d) = exp(−d²/2200) b(d)/80
    U(d) = T(d) b(d).

T bounds a one-sided tail starting at d. U bounds the sum of those tails as d advances by one each sample. Both follow from the ratio bound exp(−(2d+1)/2200) and 1/(1−exp(−x)) ≤ 1+1/x. The code evaluates the initial exponential from above via (1+x/2²⁰)^(−2²⁰), rounding upward on a 10⁻⁵⁰ lattice at every squaring.

Every contribution uses lag t−85−u plus integer multiples of M. Noncentral images of distinct commands use distinct lags. Positive images have lag at least 266+(t+P) and negative ones absolute lag at least 256+(N−1−t), using the 170 ns minimum total padding. For the standalone readout set P=0. Thus the image cost per knot including truncation is at most A=2T(256)+η. Summed over either interval the cost is at most 2U(256) plus its length times η.

* Before the cut the full and reference difference comes solely from the readout, at direct lag magnitude ≥438+(−1−t). The sum of absolute sample differences is ≤ S₋=U(438)+2U(256)+100000η.
* On the suffix compare the full experiment with standalone readout. Direct preparation lags are ≥G−84+t. Direct readout terms agree except for possible phase changes at 0 through 181, where the minimum lag magnitude is 256+(181−t) and the phase-factor difference ≤2. Pay for both sets of images. The sum is ≤ S₊=U(G−84)+6U(256)+2Nη. The terminal zero agrees.

## Spline boundary and integrated discrepancy

All sample magnitudes are ≤2. Within w knots of the cut each relevant sample is bounded by E=T(G−84−w)+T(437−w)+A, using only existing knots on each side. In grid units the interior second derivatives satisfy mᵢ₋₁+4mᵢ+mᵢ₊₁=6Δ²yᵢ with centered differences. The first and last interior values equal their own Δ²y. Thus all interior magnitudes are ≤24 by diagonal dominance. Each inward step inside the small neighborhood replaces a bound B by 6E+B/2. For the full and zero-suffix splines this gives |m₀| ≤12E+24·2⁻ʷ. On the standalone suffix |m₁| ≤4E and |m₂| ≤12E+24·2⁻⁽ʷ⁻²⁾ by the same iteration, retaining the bound on m₁. Its endpoint m₀=2m₁−m₂ has magnitude ≤20E+96·2⁻ʷ. The mismatch at the cut on either comparison is bounded by K=32E+128·2⁻ʷ.

Orient each interval with index 0 at the cut and n at its outer end. Let S bound the sum of absolute sample differences, J the absolute second derivative difference at n−1, B the sum of absolute second derivative differences at indices 1 through n−2. Then J≤2S and 2B≤24S+K+J by summing the interior equations. The outer not-a-knot rule bounds the terminal discrepancy by 2J+B. The sum over all second derivative mismatches is ≤K+2B+3J≤2K+32S. Linear interpolation integrates to at most S in absolute value. Each cubic correction basis has absolute integral 1/24 per adjacent interval, hence even using 1/8 for both intervals combined the integrated error is ≤5S+K/4.

Center the occupation sum at 4I, a scalar Hamiltonian shift. The drive norm per unit complex amplitude is 4. Variation of constants bounds the event probability error on every input by the integrated centered Hamiltonian error, using the projector centered at I/2. Combining both intervals costs

    4 (1.01·13 + 48) [5(S₋+S₊)+K/2] / 1000.

This compares a single continuous shot with a piecewise reference sharing the same initial state. Average over phases, then add the Phase XI allowance. The integer search over admissible w only tightens independent valid bounds.

## Replay and implementation scope

Run from the root with Python 3.12. The first command is rational. The second uses NumPy 2.3.5 and SciPy 1.17.0, comparing complete complex splines at quarter-nanosecond intervals. Its output is a sampled integral of a control envelope. The third uses Pulser 1.9.0 to check 18 complete command records at the knots for a 560 ns prefix. Neither diagnostic proves the continuum bound.

    python -m phase12.memory
    python -m phase12.memory --probe
    python -m phase12.memory --native

Primary implementation references at v1.9.0 include the [device](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/devices/_devices.py), [phase scheduling](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/sequence/_schedule.py), [phase jump time and modulation](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/channels/base_channel.py) and [sampling](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/sampler/samples.py). The standard 170 ns jump places the readout phase at 352−170=182 ns following a driven preparation. AnalogDevice has a 6000 ns sequence limit, 4 ns clock and 4π amplitude limit. The bounding class intentionally includes controls outside those limits. The time budget alone establishes no particular state reachability.

## Continuous example

[Forward evolution](continuous.py) starts in the all-ground state and integrates all 256 amplitudes with DOP853. Command pairs in rad/µs are (12,0) for 80 ns, (8,−48) for 160 ns and (12,48) for 320 ns. Keep the 208 or 320 ns gap and the full 4852 ns suffix, using the reference construction above for the target. For the affine test gain is 0.99 through preparation, then varies linearly to 1.01. Runs at constant gain use 1. For each of nine phases the solver recomputes the full waveform. No sector reduction. The native diagnostic also runs QutipBackendV2 on both constant-gain schedules at every phase from the ground state, with a 2×10⁻⁵ absolute solver agreement check. The affine case uses the direct solver only.

| Gap | Gain | Reference squared overlap | Mean event minus reference |
|---|---|---:|---:|
| 208 ns | 1 | 0.0121651 | −0.0000006552 |
| 208 ns | ramp | 0.0117874 | −0.000145239 |
| 320 ns | 1 | 0.0021331 | −0.0000082892 |

[Raw outputs](../runs/20261227-phase-xii/continuous.json) are numerical examples. The input is a control stress test with poor overlap. Increasing the gap improves the uniform error guarantee while changing the prepared state. Preparation performance must be reoptimized at each cut. Reproduce with `OPENBLAS_NUM_THREADS=1 python -m phase12.continuous`.
