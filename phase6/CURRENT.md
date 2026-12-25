# A displacement convention changes the ranking of preparations

[Pulser AFM optimization notebook](https://github.com/pasqal-io/Pulser/blob/03458f54d67d189f8f06217510838ad9c171d981/tutorials/quantum_simulation/Bayesian%20Optimisation%20for%20antiferromagnetic%20state%20preparation.ipynb) at the historical replay's after revision, commit 03458f54d67d189f8f06217510838ad9c171d981. The notebook has Git blob ba0a000111b522e5bcb622cae56d6728969dd720, also present in v1.9.0. Cell numbers include Markdown and start at zero.

## What differs

Cell 10 puts twelve atoms around a square of side 3R. Cell 28 defines a signed sum of connected correlations grouped by physical displacement, with the origin explicitly excluded. Its displayed bounds use positive coordinates while its prose discusses signed coordinates. We evaluate both interpretations, omitting displacement classes without any pairs. Neither assigns weight to on-site variances.

Cell 29 uses pair indices (i, i+k mod 12), averages over i and sums k from −6 to 6. This includes all on-site variances and uses the same antipodal pair list twice. The signed spatial formula and the periodic index formula are distinct functionals. Choosing the appropriate one requires the experimental objective. The calculation does not establish that the authors wanted a particular repair.

## Three deterministic comparisons

The table gives raw structure factors, before the notebook's normalization and loss transformation. Each preparation is an equal positive superposition of the indicated binary words. For these diagonal observables the incoherent mixtures have the same scores.

| Preparation | Signed nonzero spatial | Both spatial coordinates positive | Implemented ring |
|---|---:|---:|---:|
| All zero and only site 0 set | 0 | 0 | 1/12 |
| Uniform over all 4096 words | 0 | 0 | 1 |
| All zero and only sites 0 and 6 set | 2 | 1 | 1/2 |

* In the first example, only the variance at site 0 survives. Its value is 1/4. The implemented k=0 term contributes 4 × (1/4) / 12. Every spatial off-site covariance is zero, independent of the disputed signed limits.
* In the uniform product state the twelve variances are 1/4 and independent sites have zero covariance. The ring score is 1.
* Sites 0 and 6 are opposite corners. In the last state their variances and mutual covariances are 1/4. Each represented corner-to-corner spatial displacement contains exactly one ordered pair and has even parity. Thus each retained orientation contributes 1. In the ring, the offsets 0, −6 and 6 each contribute 4 × (2/4) / 12, for a total of 1/2.

Both readings of the spatial formula prefer the opposite-corner state over the uniform state. The code prefers the uniform state. Dividing by any fixed positive reference per convention preserves these orderings. Simultaneously complementing all occupations leaves covariance unchanged. This distinction survives a global inversion of the measured bit labels.

## Verification boundary

Run from the root using the existing after checkout.

    python -m unittest phase6.test_current
    python -m phase6.current after

The standard-library tests compare exact rational values with the derivations above. The second command checks the five source cells (10, 28, 29, 31 and 33), runs the exact reviewed definitions from cell 29 alone under QuTiP 5.3.1, and compares their three numerical outputs to the inferred ring values. The output arrays use the table's column order. Cells 31 and 33 bind the reference and loss context. We never run the optimizer. This is a source-specific discrepancy on mathematical input states. It establishes neither reachability with the tutorial's pulse family nor an observed change to a physical experiment. The evidence is public and excluded from the external pilot.
