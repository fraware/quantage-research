# When does the checkerboard witness survive correlated errors?

## Exact identification boundary from two scalar guarantees

Retain the [Phase XIII model](../phase13/PREP.md), including the eight-site Hamiltonian, fresh random phases, gain classes and hypothetical local rates. Use only its two [conditional true all-zero probability bounds](../phase13/prep_witness.json), averaged over the fresh phase given past observations. They are P = 0.532496192510786 (null ceiling) and Q = 0.613245755097214 (alternative floor). Enlarge the statistical hypotheses to **all** true word distributions satisfying these inequalities. This discards physical reachability, phase labels and other information. All impossibility and false-alarm examples below refer to that enlargement.

Given each true word and history, each zero bit is misreported with probability within η of a = .01 and each one within η of b = .05. Dependence within a shot is arbitrary. This assumption is much stronger than average marginal calibration on a training ensemble. Unknown channels can differ between composite hypotheses. No auxiliary calibration shots are observed.

For 0 ≤ η ≤ .01, the smallest total variation distance between one-shot reported **full word** laws is

    max(0, L − U)
    U = P(1 − a + η) + (1 − P)(b + η)
    L = Q(1 − 8(a + η)).

Indeed, to report zero on the true vacuum, at least one specified site must be correct, and on any other input at least one specified one must flip. These give U by conditioning. The union bound on the vacuum gives L. Their difference bounds total variation from below. At η = 0 the gap is 0.01363967372929804. It decreases with slope −(1+8Q) to zero at η* = 0.002309473782125246… (absolute probability, about 0.231 percentage points).

**Attainment.** For η ≤ η*, use permutation-symmetric laws. Write S for a uniform singleton and J for all ones. Unlisted probability retains the input. The following are conditional channels.

1. Null input is zero with probability P and S otherwise. On zero, emit J with probability a−η. On a singleton emit J with probability a−η and zero with probability b+η.
2. Alternative input is zero with probability Q. On zero, emit S with total probability 8(a+η). Among nonzero inputs choose J with fraction h and S otherwise. On a singleton, move the one to a uniform different site with total probability b and output J with probability s = a−b/7. Each original zero thus flips with probability b/7+s = a. On J emit S with total probability 8b/7, giving every one flip probability b.
3. Choose h = ((a−η)/(1−Q)−s)/(1−8b/7−s). This lies in [0,1] throughout by affinity and the two endpoint checks. Extend unused rows by independent nominal flips.

Both laws now put a−η on J, U or L on zero respectively, and all remaining mass uniformly on singletons. This proves equality. At η* the laws coincide. Larger tolerances contain this pair, so even arbitrarily many independent repetitions cannot uniformly distinguish the enlarged classes. No claim of optimal finite-sample complexity follows.

When L>U reject for reported zero frequency ≥ (U+L)/2. Conditional Hoeffding bounds both errors by exp(−N(L−U)²/2), below .05 for N ≥ ceil(6/(L−U)²). This sufficient rule applies to the original physical hypotheses when their bounds hold, even with history dependence.

| Absolute tolerance | Sufficient shots |
|---:|---:|
| 0 | 32,252 |
| .001 | 100,318 |
| .002 | 1,796,064 |

The old score requires independence. Take true zero with mass P, J otherwise. Flip the entire word with probability a or b respectively. All marginal rates are exact. With independent shots the zero count is binomial(1200,U) at η=0. The score crosses .573 at 632 zeros. The exact tail exceeds .954522. This illustrates how much the independence assumption buys.

**Combined budget.** For the same 8 MHz controls let C = 4γ+8κ per µs and d = .017940192510786. Substitute P = .5+d+4.852C and Q = .649185947608−d−6C. This charges dissipation over the last 4.852 µs under the null and the full 6 µs under the alternative. An extra symmetric pre-detection probability uncertainty δ increases P by δ and decreases Q by δ. Within [0,1] the sufficient region is exactly the strict inequality L>U for this rule. For the published detector example a=.025, b=.10, retain P,Q purely as scalar bounds. Set η=0 and replace the alternative input vacuum mass by Q′=U/(1−8a)≈.70742≥Q in the construction, including h. This is feasible because 0≤s≤a/(1−Q′)≤1−8b/7. Both reported distributions have mass U on vacuum, a on J and (1−U−a)/8 on each singleton. The exact replay checks all 256 coordinates and the marginal constraints on all used inputs. The channels differ across hypotheses. Shared calibrated joint channels or additional physical constraints need separate analysis. The much higher published noise rates make even the dissipative bound vacuous if inserted literally. Neither failure proves physical impossibility.

## Device and waveform audit

The [v1.9 stock AnalogDevice](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/devices/_devices.py#L71-L103) is an 8 MHz model. The [Pasqal QPU tutorial](https://docs.pasqal.com/pulser/tutorials/qpu/) displays a FRESNEL_CAN1 snapshot with non-EOM bandwidth 5 MHz, custom phase jump time zero, clock 4 ns, minimum duration 16 ns, duration limit 6000 ns, maximum runs 1000 and default model parameters .025/.10 detector errors, relaxation .01 and dephasing .2222… . These are example parameters, no live calibration or French QPU specification. With that snapshot's [minimum average amplitude](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/channels/base_channel.py#L494-L510) π/10, **10 preparation and 3 readout constant pulses fail** in the frozen decomposition. A different pulse grouping would require separate checks.

The square 5 µm motif cannot occupy nearest neighbours at right angles on the stock triangular 5 µm layout. Instead use the centered 8×8 grid of pitch 5 µm minus four corners, translating both Phase XII coordinates by −2.5 µm. All eight traps exist, minimum spacing is 5, and even a corner lies within 25 µm. For the snapshot's 60–217 traps and .35–.55 filling, [Pulser checks minimum filling only above the minimum trap count](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/devices/_device_datacls.py#L493-L530). Thus 60 passes and adding a corner requires 22 atoms. The native script uses a filling proxy on AnalogDevice. It does not import an authenticated device, establish [custom layout calibration](https://docs.pasqal.com/cloud/fresnel-job/) or authorize execution.

**Counterfactual sensitivity.** Keep all commands including the invalid blocks. Apply the same sampled Gaussian convention with [rise time](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/channels/modulation.py) round(480√2/B) ns at B MHz. Pad amplitude by one rise time and detuning by two on both sides, use transfer 2^(−2(1000f/B)²) for f in cycles/ns, delay by one rise time, crop to 6000 samples, append zero and interpolate as in Phase XII. Switch phase at 1500 ns for 5 MHz and 1330 ns for 8 MHz. The 5 MHz final sampled amplitude and detuning are .5983 and −4.0199 rad/µs, so this endpoint convention matters. RMS differences on the two real waveforms before phase application are 2.18685 and 8.26403 rad/µs, peak differences 5.94163 and 35.02605.

| Bandwidth | Reference overlap at 1148 ns | Mean zero probability | Bias |
|---|---:|---:|---:|
| 8 MHz | .922404514 | .921729970 | −.000674544 |
| 5 MHz cropped | .782442218 | .676336476 | −.106105743 |

At 5 MHz the nominal bias alone exceeds the old .01794 allowance. The model still predicts reference overlap above .5. Full-space DOP853 at relative tolerances 1e−10 and 1e−12 agreed within 3e−10 on reference and nine individual phases at 5 MHz. The 8 MHz replay matched the stored results within 1e−7. These are numerical closed-system sensitivities. The script reuses the Phase XII geometry and dynamics convention. No calibrated waveform, QPU job, hardware certification or reoptimization.

## Replay

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, deterministic. Run from repository root. First command checks exact rational rows, full-word laws and binomial tail. Second prints numerical values and tests convergence. Last requires Pulser 1.9.0 and was supplied for separate native verification.

    python -m phase14.physical | diff - phase14/physical.json
    OPENBLAS_NUM_THREADS=1 python -m phase14.physical --surrogate
    python -m phase14.physical --native
