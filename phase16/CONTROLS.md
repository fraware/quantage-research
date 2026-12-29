# A 5 MHz replacement for the eight-site checkerboard experiment

The [earlier sensitivity test](../phase14/PHYSICAL.md) kept commands that failed the amplitude check and cropped the tail. This cycle changes both command trains, their timing and the preparation checkpoint. The replacement is an offline design. There is no live device specification, measured waveform, measured joint calibration or hardware observation here.

## Device and schedule

Use the [Pasqal FRESNEL_CAN1 tutorial snapshot](https://docs.pasqal.com/pulser/tutorials/qpu/) as a constraint set for non-EOM operation. It displays 5 MHz bandwidth, zero custom phase jump time, minimum average nonzero amplitude π/10, maximum amplitude 4π, maximum absolute detuning 20π in rad/µs, 4 ns clock, minimum duration 16 ns, total limit 6000 ns and at most 1000 runs per job. Use the same nominal level-60 interaction and eight-site geometry as [Phase XII](../phase12/continuous.py). Translate by (−2.5,−2.5) µm to embed in an 8×8 square grid of pitch 5 µm with four corners removed. The 60-trap layout relies on the [Pulser v1.9 minimum-trap exception](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/devices/_device_datacls.py#L493-L530). This is not a pre-calibrated grid. [Pasqal requires calibration of custom layouts](https://docs.pasqal.com/cloud/fresnel-job/). The optional native check uses an offline device proxy with a global Rydberg channel. It verifies the register, timing with fall time and all nine sampled waveforms. The proxy omits EOM and dissipative settings.

| Interval in ns | Operation |
|---|---|
| 0–1200 | 60 preparation blocks of 20 ns at phase zero |
| 1200–1800 | Idle, with reference cut at 1636 ns |
| 1800–5640 | 48 readout blocks of 80 ns at a common phase 2πk/9 |
| 5640–6000 | Idle guard |

Every constant block has amplitude in [.32,12.55] and absolute detuning ≤60. The amplitude floor applies to commands. Gaussian response tails are not additional commands. Use [Pulser's channel definition](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/channels/base_channel.py) at 1 ns resolution with rise time 136 ns. Pad each end by 136 samples for amplitude and 272 for detuning, then multiply Fourier modes by 2^(−80000 f²) with f in cycles/ns. Retain the 6000 samples starting at pad−136. Detuning starts and ends at zero before modulation. The [phase assignment](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/sequence/_schedule.py) changes at 1800 ns. Rotate the sampled amplitude from this time onward. Append one zero at index 6000 and interpolate the two drive quadratures and detuning with not-a-knot cubic splines. The final sampled magnitudes are below .00021 rad/µs. This is a declared endpoint convention.

## Search and independent checks

[Search](search.py) uses the existing midpoint Strang adjoint with nominal gain. Optimize preparation and reverse readout separately, both from vacuum toward (|85⟩+|170⟩)/√2. Readout reversal works at zero phase by symmetry of each instantaneous Hamiltonian. For preparation, test four starting points in order, the stretched previous solution, that solution with a low-amplitude tail, a flat drive and a sine envelope. Final surrogate scores were .827447, .812039, .827558 and .874271. Preserve the last one. For readout use the prior resampled commands, reaching .997899 reversed surrogate overlap. The solver limits do not establish global optimality. The random directional gradient checks use seed 16. [Preparation](prep.json) and [readout](read.json) record rounded commands and convergence traces.

[Full-space replay](controls.py) propagates the actual complex drives with DOP853. At relative tolerances 1e−10 and 1e−12 the largest ket component difference was below 2.5e−9. [Stored results](controls.json) give reference overlap .874276435457, mean reported by the ideal all-zero event .873368242657, and bias −.000908192800. The mean is over nine phases. These predictions precede detector errors. The numerically isolated read effect differs from the target projector in operator norm by .01959525 or less. Agreement for this preparation alone would understate the error on general inputs.

## Fixed-point bounds

[Certificate](certificate.py) uses the integer residual method and proof of [Phase XI](../phase11/FILTER.md) with the following changes.

1. The transfer coefficient 80000 replaces 31250 both in the exponential and cutoff at 96 binary orders. The retained exponent divided by 128 is still below one. The omitted kernel error stays below 10⁻²⁷. At most 6000 commands on the 1 ns grid of magnitude ≤60 still leave sample error below 2/Q after flooring, Q=10¹². A masked signal zeroes a subset of knots before interpolation. The spline residual test now covers the entire 6000 ns, including reversed splines. The same 8/Q continuous error applies separately to each masked or unmasked real signal.
2. With zero suffix, propagate the reference to 1636 ns. With zero prefix, propagate the transpose of the phase-zero read segment in reverse order from 6000 to 1636 ns. For this comparison only, apply the chosen read phase over the entire suffix. Propagation uses static node 4 (gain one), degree 13 and the unchanged geometry. For vector residual e charge e(2+e) on the projector. The Hamiltonian perturbation from amplitude and detuning is at most (4+8)8/Q per µs. Averaging the nine conjugations leaves equal Hamming-weight blocks since weights range from zero to eight. The existing Frobenius inner product bounds the norm of the resulting effect minus the target. It applies also to the conjugate column, since the target is real.
3. For the actual phase schedule, let A,B denote the filtered preparation and readout drives independently. Subscripts 0 and 1 mean keep only samples before and after the phase boundary respectively, then spline. Put z=exp(iφ). By linearity the prefix drive discrepancy from isolated preparation is (z−1)A₁+B₀+zB₁. The suffix discrepancy from isolated readout is A₀+zA₁+(1−z)B₀. Detuning leakage equals the readout detuning on the prefix and the preparation detuning on the suffix. Bound |z−1| by two. Integrate the absolute polynomial coefficients on each interval, charging the spline error. Duhamel gives the sum of four times the drive area and eight times the detuning area. The vector distance bounds event error for pure states by centering the event projector at I/2, extended by convexity to mixtures.

The [rational replay](certificate.json) encloses nominal reference overlap in [.874276435301,.874276435616]. The isolated readout, prefix and suffix error ceilings are .026502213944, .000000017212 and .006186139321. Their unrounded sum rounded upward is .032688370475. The nominal mean true vacuum probability is at least .841588064826. These are computational bounds conditional on the specified closed-system Hamiltonian, sampling and interpolation. The certificate is independent of the optimizer and floating-point ODE, but reuses previous arithmetic code. No Lean proof of this numerical pipeline is claimed.

## Conditional detector budgets

[Bridge](bridge.py) derives new inputs for [the paired rule](../phase15/PHYSICAL.md). Let A be the certified reference fidelity floor and E the total bias ceiling above. For unknown real post-filter multiplicative drive gain within 1±η, let U and V be preparation and readout absolute drive area bounds (11.429 and 27.813 rounded up). Use the same gain function in the isolated preparation and corresponding physical prefix. Keep the gain independent of the randomized phase. The reference fidelity floor becomes A−4ηU. The bias ceiling becomes E′=(1+η)E+4ηV. The first term covers amplified leakage and the unchanged nominal readout estimate. The second covers readout gain mismatch. Null and alternative true vacuum bounds are P=.5+E′ and Q=A−4ηU−E′ clipped to valid probabilities. The null concerns any reference state of fidelity ≤.5 in the model. The alternative uses the certified preparation floor. Intermediate fidelities are unrestricted.

Assume stable independent shots, uniformly randomized phases, a true vacuum reporting floor of .80 and a maximum nonvacuum leakage of .10. These are hypothetical per-word envelopes, not measured here. [Integer Bernstein designs](bridge.json) use these new P,Q, with calibration contrast S−P R. In the nominal case at zero drift, 225 science shots and 113 matched vacuum reference shots suffice for either model-conditional error below .05. At η=.0005 and zero drift the total becomes 1407. At η=.001 the margins no longer certify separation. This is not a proof of impossibility. Prior budgets refer to different assumptions. A reference preparation must be independently justified at the same trap order, timing and filtering. The [published device example](https://docs.pasqal.com/pulser/tutorials/qpu/) includes substantial dephasing and relaxation absent from this model. Public example noise parameters and sample histograms do not provide matched joint calibration, a common drift limit, or the required physical response. No hardware budget is recommended from these ideal figures.

## Reproduction

From the repository root, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, g++ 14.2.0 locally. Native option needs Pulser 1.9.0. Search is optional, platform dependent and separate from replay.

    export OPENBLAS_NUM_THREADS=1
    python -m phase16.controls
    python -m phase16.controls --native
    python -m phase16.certificate | diff phase16/certificate.json -
    python -m phase16.bridge | diff phase16/bridge.json -
    g++ -std=c++17 -O3 -march=native -ffast-math -fPIC -shared phase13/prep_search.cpp -o /tmp/control16.so
    for i in 0 1 2 3; do python -m phase16.search /tmp/control16.so prep /tmp/prep16-$i.json "$i"; done
    python -m phase16.search /tmp/control16.so read /tmp/read16.json 0
