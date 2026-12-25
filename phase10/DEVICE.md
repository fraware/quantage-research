# Does an analog readout pulse implement the equatorial observable?

The [protocol](../runs/20261225-phase-x/protocol.md) specifies the 16 Phase IX selections at the ideal missing-corner condition. Each seed contributes the signed and periodic Bayesian winners, in this order. A five-angle parity test assumes identical, independent rotations followed by computational readout. A simultaneous analog Rydberg drive also evolves the interaction. The difference is large for this particular pulse.

## Model and implementation

Use [Pulser 1.9 hardware specifications](https://pulser.readthedocs.io/en/v1.9.0/hardware.html), [basis conventions](https://pulser.readthedocs.io/en/v1.9.0/conventions.html), [pulse definitions](https://pulser.readthedocs.io/en/v1.9.0/apidoc/_autosummary/pulser.pulse.Pulse.html), [scheduling](https://pulser.readthedocs.io/en/v1.9.0/apidoc/_autosummary/pulser.sequence.Sequence.html) and the [pinned Hamiltonian implementation](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-simulation/pulser_simulation/hamiltonian.py). AnalogDevice lists a global Rydberg channel with 4 ns clock, 16 ns minimum duration and maximum amplitude 4π rad/µs. Its interaction coefficient is 865723.02 rad µm⁶/µs. At 5 µm the nearest-pair angular frequency is 55.41 rad/µs, exceeding the proposed drive of 12.27 rad/µs. Over 128 ns the ratio of timescales gives no small-interaction justification.

Use bit order g,r. The positive-frequency drive connects g to r with coefficient Ω exp(iφ)/2. For a resonant pulse of area π/2 and zero interaction, the operator measured by Z after the pulse is cos(φ+π/2)X + sin(φ+π/2)Y. Choose φ=kπ/5−π/2 modulo 2π. All phases differ from the preparation phase. Keep Pulser's default scheduling, which inserted 340 ns before each new pulse. This delay itself carries interaction. No use of a forced zero delay in native emulation.

For weight operator N, diagonal pair potential V and D=exp(iφN), the command propagator is

    D exp(−i·0.128·[V+(Ω/2)Σ Xᵢ]) D† exp(−i·0.340·V).

Conjugating the computational parity by this propagator yields the interacting observable. [device.py](device.py) computes these matrices, also setting V=0 and removing just the delay for controls. A second implementation replays the full sequence from the pinned tutorial with QutipBackendV2. Both calculations assume ideal control inputs with no output bandwidth filtering, no decoherence and no readout errors. QuTiP's numerical sampling and integration differ from the piecewise-constant calculation. The native run uses probabilities, not shot counts.

## Failure analysis

Let F project onto the symmetric checkerboard cat, T onto both target words, L onto all other words of weight four and P equal the mean of the five measured parity operators. The ideal linear interval for fidelity is the expectation of (T+P±L)/2. Its smallest state-uniform nonnegative upper correction equals

    max(0, λmax[F−(T+P+L)/2]).

For the lower endpoint take max(0, λmax[(T+P−L)/2−F]). The variational principle proves both formulas. We also evaluate the tighter population interval by replacing the leakage radius with the sum of geometric means over the other complementary weight-four pairs, and intersecting the inferred target coherence with its own positivity bound. An empty intersection itself rejects the assumed model.

| Readout | Maximum absolute parity error | Tighter interval failures / 16 | Linear failures / 16 |
|---|---:|---:|---:|
| Product rotation | <10⁻¹¹ | 0 | 0 |
| Interaction, no delay | 0.941 | 16 | 16 |
| Interaction, scheduled | 0.938 | 16 | 15 |
| Full native sequence | 0.936 | 16 | 15 |

One tighter interval is empty in each scheduled calculation. Native and scheduled parities differ by at most 0.00224. In the native calculation the largest linear violation is 0.3493 or less. The scheduled Hamiltonian needs state-uniform corrections of about 0.630 and 0.633 for lower and upper endpoints, respectively. All reported eigenvalue estimates here use floating point. This invalidates direct use of this particular pulse with the ideal decision rule. It does not exclude other readout pulse shapes or observables.

## Reproduction and limits

From the repository root with the Phase IX dependencies and pinned Pulser tutorial checkout, run

    OPENBLAS_NUM_THREADS=1 python -m phase10.device after

For the isolated command calculation use

    OPENBLAS_NUM_THREADS=1 python -m phase10.device --model-only 340

Neither path submits jobs to hardware. The emulation uses free coordinates. Hardware eligibility, including layout, filling, modulation and calibration, needs a separate check. See [the exploratory repair](REPAIR_DEVICE.md).
