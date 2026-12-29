# Cohort I · preparation and measurement

Prospective internal convenience sample of public Qiskit Python source. Target 20 distinct owners. Freeze selection and prediction methods before any retrieval. No manual access to names, code, snippets or histories before sealing all predictions, proposed edits and abstentions. No execution of third-party code. The curator will read the retained texts after sealing while blind to predictions. This is internal separation of roles. Neither training independence nor external custody is established.

## Ordered queries

Request up to 60 results per GitHub code search. Append `extension:py size:<6000` to each. In each group retain the first ten eligible files in returned order across queries. Report shortfalls on exhaustion. No substitutions or transfers. Skip inaccessible results and duplicate paths already tried. Retrieval in batches is allowed. Stop eligibility at the cap.

| Group | ID | Query |
|---|---|---|
| GHZ | a | `"QuantumCircuit" "GHZ state" "measure" "counts" "range"` |
| GHZ | b | `"QuantumCircuit" "GHZ state" "measure" "counts"` |
| GHZ | c | `"QuantumCircuit" "GHZ" "measure_all"` |
| GHZ | d | `"QuantumCircuit" "GHZ" "measure"` |
| Bell | e | `"QuantumCircuit" "Bell state" "measure" "counts" "expected"` |
| Bell | f | `"QuantumCircuit" "Bell state" "measure" "counts" "def"` |
| Bell | g | `"QuantumCircuit" "Bell pair" "measure"` |
| Bell | h | `"QuantumCircuit" "Bell state" "measure"` |

## Screening

Require a Qiskit import, QuantumCircuit construction and measure or measure_all call in the same file. Require GHZ or Bell in a comment, quoted line or function definition for its group. These lexical cues nominate claims. Adjudicate actual meaning and workflow completeness only after sealing. Do not select by gate arrangement, predicted results, availability of edits or observed faults. Preserve unsupported and incomplete cases.

Keep one file per owner globally. Exclude prior owners and repeated source texts known from the local project snapshots including both Phase XVI draws. Require UTF-8 under 6,000 bytes, a matching pinned commit and complete standard MIT terms in root LICENSE with matching Git blob identifiers. Apply Phase XVI H exclusions to metadata and source, including credential references, security and communications protocols, correction histories, benchmark or deliberately defective fixtures, vendored code, external source attributions and incompatible licensing. Exclude unfinished exercises marked TODO or FIXME. Record later exclusions at original positions and omit restricted material from redistribution. No claim of representative sampling.
