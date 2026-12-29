# G · pre-inspection source selection

One internal convenience sample. Target 30, admissible 20–30. Stop at 30 or exhaustion. Report a shortfall if fewer than 20. No substitute files after prediction. IDs G01 onward refer to phase16 only. The older Phase XI G labels belong to a different study.

After the engine freeze, use GitHub code search in the following order. Retrieve up to 30 hits per query and process in returned order within a query. Stop each query at its indicated cap. Prefix each with `"QuantumCircuit"` and suffix with `extension:py size:<3000`. Use the first eligible path per repository. Exact duplicates across the selected cohort or available older source snapshots are ineligible.

| ID | Search terms | cap |
|---|---|---:|
| a | `"create entanglement" "qc.h" "qc.cx"` | 5 |
| b | `"entanglement" "qc.h" "range" "qc.cx"` | 5 |
| c | `"entangled state" "qc.h" "qc.cx"` | 4 |
| d | `"GHZ" "qc.h" "qc.cx"` | 4 |
| e | `"W state" "qc.cx"` | 4 |
| f | `"Bell state" "qc.h" "qc.cx"` | 4 |
| g | `"superposition" "qc.h" "entangle"` | 4 |
| h | `"entanglement" "qc.h" "qc.cx"` | 6 |
| i | `"superposition" "qc.h" "qc.cx"` | 6 |
| j | `"GHZ state" "qc.cx"` | 6 |
| k | `"Bell pair" "qc.cx"` | 6 |
| l | `"superposition" "qc.h"` | 10 |
| m | `"entangled" "circuit.h"` | 10 |
| n | `"entanglement" "circuit.cx"` | 10 |
| o | `"superposition" "circuit.h"` | 10 |

Use only complete UTF-8 Python files at pinned commits with a complete root LICENSE matching standard MIT terms, including copyright. Verify Git blob IDs on the original bytes. Require Qiskit import, QuantumCircuit construction, at least one .h or .cx call and one of the selected state terms in a comment or quoted line. Reject metadata or text indicating security applications, secret-bearing files, copied environments, correction archives or incompatible license notices. Omit previously used repositories identified from the available project manifests, and report limits on exclusion coverage. No semantic, syntax-success, applicability or correctness screen. Unavailable or unverifiable candidates are skipped. No history lookup.

All selection and serialization must run mechanically. Before the prediction seal no source, snippets, paths, author identities, corrections or candidate claims should be shown to the model. Only aggregate progress, errors with data suppressed and whole-cohort digests. Source code is inert data. No claim of external blinding, external custody, novelty to model training, independence of templates or representative sampling.
