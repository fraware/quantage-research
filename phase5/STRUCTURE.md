# Structural inference for ground–Rydberg readout

The input is a complete ASCII module (up to 4096 bytes) and an ordered tuple of 1–4096 distinct nonempty site names. [Pulser 1.9.0 conventions](https://pulser.readthedocs.io/en/v1.9.0/conventions.html#measurement-samples-order) put the first registered atom on the left of the string. In this basis a one denotes Rydberg excitation. A register permutation can change the physical site measured by identical code.

## Evidence from existing implementations

We scanned the existing [basis](../qualification/basis_fixture.py) and [order](../qualification/order_fixture.py) callbacks before perturbations. Both select character zero. On order (z,a) this means site z and on (a,z) it means site a. A preparation exciting only z gives a distinguishing one-shot pair 10 and 01, respectively. Both represent the same labelled state. This is intentional position sensitivity in development fixtures. The result provides no evidence of a newly discovered scientific defect. The two fixtures predate this experiment and share a project and measurement convention.

## Recognition and guarantee

Run from the repository root with Python 3.12 and the standard library.

```python
from pathlib import Path
from phase5.structure import infer, witness

source = Path("qualification/order_fixture.py").read_bytes()
left = infer(source, ("z", "a"))
right = infer(source, ("a", "z"))
assert left.mask == right.mask == 1
assert left.support != right.support
assert witness(left, right) == ({"10": 1}, {"01": 1})
```

The recognizer admits an isolated compute_observable(counts) module or either fixture's exact prefix up to the callback. Prefix digests bind the imports and builder. The callback itself is parsed, without import or execution. A reconstructed AST must equal the entire remaining module modulo source locations. Permitted instrumentation is fixed separately for each prefix. The return is an optional float cast of an integer sum of multiplicities filtered by one or two distinct positive bit predicates, divided by the sum of all multiplicities. Only plain generator targets and constant in-range indices are supported. Failure raises Unsupported. A certificate should be recomputed from reviewed bytes and actual order, never accepted from an untrusted constructor.

For a plain dictionary of binary strings of the exact width and nonnegative built-in integer counts of total mass between 1 and 2^53 inclusive, the checked histogram copy preserves every entry. The generator contributes a count precisely if each selected character is one. Thus on a deterministic input the scalar is exactly the positive AND on the inferred positions. On mixtures the inferred rational is its empirical mean. Python returns a floating quotient, exact for these 256-shot captures, potentially rounded for other masses. Arm-specific indices must be mapped back to named sites before comparison. Equal named supports give identical means on physically aligned histograms. When sets differ, exciting the smaller by inclusion, or either set if incomparable, provides a distinguishing deterministic input. Both claims assume a common labelled register.

No external membership assertion is needed within this fragment. Source access can decide agreement directly without probes. The adaptive decision-tree bounds concern a weaker information model with only query access. Do not mix the costs of these two settings.

## Verification and trust

Run `python -m unittest phase5.test_structure`. Four tests cover the original code, rejected syntax and invalid inputs, and generated singleton/pair forms on every permutation through four sites. The latter compare all pure inputs, a mixed histogram and distinguishing examples with the separate production estimator. After the existing Phase I capture and validated replay, run `python -m phase5.structure evidence/capture.json`. This checks the basis source digest and compares the inferred mean to every returned scalar on the 442 recorded histograms across 33 register orders. The existing replay independently checks capture integrity, scheduling and register identity. Structural replay alone does not authenticate evidence.

Assumptions include ordinary CPython semantics and standard modules, intact builtins, stable plain inputs, successful diagnostic output, source-to-runtime identity and correct order provenance. Names, runtime bindings, site alignment, the parser and the checker have no Lean proof here. The recognizer does not certify external dependencies, arbitrary Python, hardware fidelity, arbitrary state preparation, or scientific intent. The capture uses the local noiseless MockDevice profile. No QPU submission is involved.
