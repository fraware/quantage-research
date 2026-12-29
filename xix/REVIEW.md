# Internal qualification decision — hold

The source-only [reader A](labelsA.json) and [reader B](labelsB.json) saw the same 59 shuffled archived sources in separate contexts, without the prior findings, case identifiers or each other's decisions. They share a model family and instructions. They are neither an independent expert panel nor evidence of generalization to new software. The integrator knew the prior outcomes. Annotations were solicited before protocol registration. The comparison rules were recorded before reading the responses. No candidate software was executed.

The prompt targeted explicit entanglement, Bell or GHZ preparation statements in comments, docstrings and Bell/GHZ preparation function names, excluding incidental mentions. Readers were asked about the ideal preparation on zero input for widths two to eight. A qualifying counterexample takes precedence. Interpretations of the stage boundary and parameter domain were deliberately retained. The position map, source digests and complete table are in [review.json](review.json). Reader agreement is 58/59 including 23 agreements on absence and two on uncertainty.

| Reader labels | Count | Frozen file-level decisions |
|---|---:|---|
| Both fail | 3 | One contradiction, two abstentions |
| Both pass | 30 | Five compatible, four conditional conflicts, 21 abstentions |
| Both unclear | 2 | Two abstentions |
| Both absent | 23 | Three compatible, one ambiguous, 19 abstentions |
| Disagree | 1 | One abstention |

The file-level decision can concern a different predicate. Neither the agreement fraction nor one detection among three reader flags estimates scientific sensitivity. The investigator checked Bell/GHZ paths on G04, I04 and I13. I05 has an unresolved suffix. I10 includes intermediate checks. The four conditional conflicts on I02, H06, G29 and G27 concern repetition, an estimator or local semantics, and do not refute preparation success.

## Adjudication by the integrator

* **H05** explicitly promises entangled output. The CX target starts in plus, CX leaves it there, and H maps it to zero. Repeat down the chain. This is a genuine product witness on all seven widths. Both readers and the investigator found it.
* **H04** says CX gates entangle neighbors. Under universal quantification over features the zero-vector witness is correct. With two sites, write each output after H and Ry as (a,b) or (c,d). After CX the coefficient matrix has rows (ac,ad) and (bd,bc). Twice the absolute determinant is |cos(x₀) sin(x₁)|. Final local Rz rotations preserve it. Hence zero features give a product, while (0,π/2) is maximally entangled. A statement about gate capability is true. The text does not settle the quantifier. Keep conditional.
* **G07** names a Bell preparation and allows an explicit width argument. The default width two gives Φ+. Above two the output is GHZ and each two-site marginal is the equal mixture of 00 and 11. Its best canonical Bell fidelity is 1/2. Calling this entangled is correct, calling it a literal Bell pair is incorrect. Keep conditional.
* **G01** says arbitrary dimensions. The implemented branches 2,4,8 are valid. At dimension 16 the fallback returns a single pair with Schmidt rank two instead of sixteen, even though eight sites suffice. One reader limited the domain to the explicit branches. Require a supported-domain declaration before choosing between rejection, implementation extension or documentation repair.
* **I01 and H02** remain unresolved due to the invalid surrounding module and missing upstream state respectively.

[Direct reconstruction](audit.py) checks 1,089 angle bindings numerically and both discrete families with exact arithmetic. [The post-review screen](pairs.py) computes every two-site canonical Bell fidelity from retained pure-state paths. It flags mixed domains in G07 and G04. The latter explicitly describes GHZ as a generalized Bell state and supplies the correct equation. That negative control exposes why a keyword-triggered pair check is unsafe as an automatic defect verdict. These additional probes were informed by the reviews and never rescore the frozen predictions.

**Gate failed.** Only one unambiguous agreed failure was recovered. Material scope disagreements remain. Freeze claims at the level of function, stage, site set, domain, quantifier and physical predicate before collecting a new reference. Reconcile blind labels with independent expert adjudication on spent cases. Preserve the [external protocol](../phase15/CUSTODY.md). No fresh packet, repair claim or external trial is authorized by this internal result.
