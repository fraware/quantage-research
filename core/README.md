# Scientific investigation on measured circuit paths

Use this directory from the root of the QuantAge repository. It depends on the archived Phase XV–XVII modules. [Current results](../runs/20261229-phase-xviii/summary.md) and [input freeze](../runs/20261229-phase-xviii/freeze.sha256) document the development cohort.

    python -m core.investigate packet.json
    python -m core.qualify
    python -m core.qualify --records
    python -m core.qualify --patch
    python -m core.checks

Use Python 3.12 with NumPy as in [CI](../.github/workflows/phase11.yml). The separate Qiskit 2.2.3 job runs python -m core.native. No original implementation is imported or executed. The research interpreter is intended for bounded trusted corpus files, not as an isolation mechanism. Use a resource-limited offline environment for new inputs.

## Input and output

A packet is a UTF-8 JSON object with exactly four nonempty strings. Source contains Python. Context contains contemporaneous statements. Domain is ideal or diagnostic. Environment is ideal or static. Other domain and environment strings force abstention. Never rewrite a scientific document to fit the parser during evaluation. This example tests a builder whose state remains separable.

    {"source":"def prepare():\n    q = QuantumCircuit(2)\n    q.h(0)\n    q.measure_all()\n    return q\n","context":"prepare: produces entangled states","domain":"ideal","environment":"ideal"}

An optional context line starting with the function name and a colon associates a family with that function. The default development packets include no additional claims. The program parses a small set of assertion phrases and equations, direct docstrings, adjacent comments, exposed argument descriptions and explicit call bindings. It uses no LLM, learned intent ranking or author answers. It treats simple aliases and a bounded subset of loops, conditionals and functions as defined by the reused [tracer](../phase17/scope.py). Sizes 2 through 8 are probes, never an inferred universal domain. Statements outside the recognized fragment, misleading comments and imported behavior remain potential sources of error. The tracer presumes ordinary Qiskit definitions and standard names. It does not establish Python execution equivalence. Name shadowing, partial traces and unrelated statements are not generally resolved.

The primary decision describes the cited predicate only. Every output retains workflow status unverified. A contradiction requires a supported product witness or literal-law mismatch. Conditional conflicts depend on the displayed interpretation. Ambiguity describes a nonidentifiable mathematical target. Compatibility covers selected predicates and the tested bindings. Abstention covers missing support or an unresolved scope. Subsidiary evidence is preserved even if another finding takes priority. The development adapter has more categories than the external scorer. It is not a qualified replacement for the external submission format.

## Computation and trust

* [State arithmetic](states.py) uses unnormalized integer vectors. The common factors from H cancel in norm ratios. The supported real gates are H, X, Z, identity, CX, CZ, CCX and SWAP. Compare every bipartition to a nonzero pivot to detect rank one. Cost is exponential in register size. Sites use little-endian bit indexing. Readout strings are flattened high classical bit first, not formatted multiple-register keys. A simultaneous product-basis outcome with probability one implies a product state. The all-cut repair criterion is stricter than the original nonproduct threshold.
* [Binding](infer.py) keeps weak family hypotheses distinct from exact intermediate ket tests. [Investigation](investigate.py) composes the prior literal-law screen, [receiver analysis](dependencies.py), [folding](folds.py) and [estimator checks](estimators.py). They include retrospective specializations. The fold check measures unitary exponent and exposure before optimization for positive odd factors 1,3,5,7. No physical noise scaling or backend compatibility is implied. Separable adversaries for two-basis threshold claims range over real X/Z product states of three to five sites. Their ideal uniform-support histograms ignore detector error and finite-shot fluctuations.
* The CX/CZ edit search preserves recovered bindings, maps, stages and unaffected paths and rejects partial paths. It prioritizes all-cut entanglement. Check dependent measurements, timing, physical feasibility and author intent separately. A conflicting expected-output phrase in the supplied context suppresses the edit. This guard cannot infer all such dependencies.
* [Experiment design](ADAPTIVE.md), [histogram identification](HISTOGRAM.md), [calibration](CALIBRATION.md) and [prior comparisons](PRIOR.md) report distinct scopes. These utilities do not compose into a hardware certificate.

## Qualification limits

All 59 files were available during development. Their labels and failure histories informed rule construction. No external pilot packets, author corrections or human grades were collected here. To qualify, use an independently labeled development set including valid returns, partial paths, wrong-stage comments, changed parameter scopes, noise and preservation requirements. Freeze a decision mapping and require agreement with blinded reviewers before the externally held trial. Never convert selected compatibility into complete workflow correctness.
