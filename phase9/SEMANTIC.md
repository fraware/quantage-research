# Pair laws, index support and normalization

## Scope and separation

The [corpus](corpus.json) and [compiler](semantic.py) were frozen at 286484e before retrieving the QUBO notebook in this cycle. Four earlier Pulser notebooks are development inputs. The fifth was selected through its documentation link. All five are public and belong to the same ecosystem. The QUBO mapping shares much of its source with MWIS. This is a weak transfer check, with no external custody, independent ground truth or assurance against prior exposure. No correction history was consulted. The [matrix statistic extension](statistic.py) was developed **after** reading the QUBO result and is excluded from frozen coverage.

The extractor never executes a cell. It scans Markdown and Python separately without relying on fixed cell numbers or notebook titles. Law stores a reduction, a coefficient label, division by ħ, an inverse exponent, a rational scale and explicit zero-based undirected pairs. Multiplicity is retained. The mathematical path expands the integer bounds of nested TeX pair sums and extracts radial terms. A limited vocabulary supplies a maximum or minimum over connected or nonconnected pairs. The Python path derives pair multiplicities using actual loop bounds, scalar matrix guards and coordinate subscripts. It converts a minimum distance in a positive inverse power into a maximum interaction, and conversely. A separate path recognizes an all-pairs pdist kernel, including scalar factors on either side of squareform.

The physical model assumes distinct sites, positive interaction coefficient, Euclidean positions, usual NumPy and SciPy semantics, adjacency encoded by nonzero off-diagonal entries, and register indices or q-prefixed labels matching matrix order. The interaction_coeff attribute is interpreted as C₆/ħ in angular-frequency units. The finite reference universe comes from a symmetric numeric matrix literal. The mathematical translation thus shares the input matrix with the code. It does not derive device constants, unit conversions, spin-operator actions, or admissibility on hardware.

## Frozen findings

The [frozen report](../runs/20261223-phase-ix/semantic.json) has one extremum candidate in five notebooks. Four abstain on extrema. In the [MWIS example](https://github.com/pasqal-io/Pulser/blob/03458f54d67d189f8f06217510838ad9c171d981/tutorials/applications/QAA%20to%20solve%20a%20MWIS%20problem.ipynb), the reference nonedges are (1,2) and (1,3). Code visits only (1,3) and multiplies by ten. The first discriminating permutation of a small integer grid is (0,1,2,7). With unit coefficient the literal maximum is 1 and the code returns 5/23328. Removing the scale leaves 1/46656. This mathematical input separates indexing from scaling, without implying hardware reachability. This discrepancy was already known from phase VIII.

Two vector fields were retrieved. The [QUBO example](https://github.com/pasqal-io/Pulser/blob/03458f54d67d189f8f06217510838ad9c171d981/tutorials/applications/QAA%20to%20solve%20a%20QUBO%20problem.ipynb) matches the recovered unit-prefactor kernel on all ten pairs. The MWIS coordinate fitting objective uses a factor 1/4. The comparison strips the Hamiltonian sum to inspect the radial field alone. A fitting objective may intentionally rescale the field. Treating this flag as a confirmed physical error would be unjustified.

## Post-selection result

The [extension report](../runs/20261223-phase-ix/statistic.json) recovers a median in QUBO. The phrase referring to the median of the entries of Q suggests all 25 entries, giving 0.85604541. Code takes the median of the 20 strictly positive entries, giving 3.13810197. The five omitted entries are the negative diagonal. The positive interaction scale may well be the intended quantity. Neither correctness nor downstream impact can be inferred from this difference alone.

## Verification and limits

Seven tests cover equivalent reorderings, fresh names, independent changes to the domain, reducer, units, scale and exponent, and rejection of unsupported constructs. An independent replay harness binds the entire two notebook files by digest and executes only reviewed cells. It compares the mapping loss on three coordinate sets per notebook, the generated MWIS witness and both QUBO medians. These pins and cell indices belong only to the test oracle. The report's field matches alone do not prove that the matched code is called with the inferred inputs.

The compiler is a bounded candidate generator. It links by compatible fragments in a common document, without resolving control flow, lexical scope, overwritten variables, intervening prose, negations, external preprocessing or all factors outside a TeX radial fragment. Distinct scopes and unrelated arrays can therefore create spurious links. Matrix binding is optional in the underlying math parser but required in this scanner. Unsupported expressions, including a median in the original grammar, limit recall. Skipped cell indices are diagnostic, not an exhaustive coverage accounting. Absence of a flag is never a certificate. No accuracy or prevalence estimate follows.

Use the same pinned after checkout as phase VIII.

    python -m phase9.semantic after
    python -m phase9.statistic after
    python -m unittest phase9.test_semantic
    python -m phase9.test_semantic after
