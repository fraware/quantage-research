# Compiling the AFM observable

Run from the repository root with a Pulser checkout named `after` at
[03458f54](https://github.com/pasqal-io/Pulser/tree/03458f54d67d189f8f06217510838ad9c171d981).
Use CPython 3.12 and the standard library.

```sh
python -m phase7.contract after
python -m unittest phase7.test_contract
python -m phase7.test_contract after
```

The first command reports the source hashes, two spatial interpretations,
loop parameters, coefficient counts and exact witnesses. The last requires
the original cell pins and tests edits in memory. The API `weights(root)`
returns three maps from sorted site pairs to rational coefficients of
population covariances, in prose, display and implementation order.

## Extraction boundary

The Bayesian optimisation notebook uses a twelve-site square perimeter.
Cell 10 is checked against the reviewed geometry in `phase6.current`.
The parser for cell 28 recognizes two display equations and the displacement
sentence following them. It ignores introductory and interstitial prose.
The fixed inner equation requires a connected correlation averaged over
ordered pairs with the specified vector difference. The outer grammar
captures scale, parity base, bounds and exclusion of the origin. Empty
displacement bins contribute nothing, an explicit convention where a
literal denominator would vanish. The display requires both coordinates
positive. Applying the broader signed domain from the sentence to the
outer sum gives a second reading. The sentence could simply describe the
domain of the inner function. We retain both without deciding intent.

Cell 29 is parsed as Python without execution. A bounded integer interpreter
evaluates the two range endpoints, scale and parity base. The periodic
index is checked for either direction. A digest of the normalized AST
rendering after replacing those five fields binds the rest to reviewed
helpers and control flow. This depends on the Python unparser. The
translation assumes the usual projector, tensor ordering and expectation
semantics, unmodified bindings and register order. Simultaneously
complementing all occupancies preserves covariance. The extracted loop
runs from −6 through 6, includes site variances and counts both antipodal
offsets. Each bin is normalized before combining transposed pairs.

This is a restricted source translator for a previously examined case.
An unsupported form fails the check. It cannot certify arbitrary Python,
interpret general mathematical prose or resolve which observable a
scientist intended. The comparison covers the structure factor before
any later loss transformation. The tests compare the tables with earlier
expansions, vary bounds and factors, check equivalent index reversal and
reject changes to the covariance, displacement, modulus or normalization.

## Complete probes and minimal discrepancy

For a set of sites S, assign equal probability to the all-zero word and
the indicator of S. The covariance of sites i and j is 1/4 exactly when
both lie in S and zero otherwise. Singletons recover every diagonal.
Each two-site score then determines the remaining coefficient for that
pair by subtracting the two singleton scores and multiplying by four.
Consequently these n(n+1)/2 scalar queries separate every pair of
canonical covariance forms. For unrestricted real weights fewer fixed
scalar queries leave a nonzero linear kernel.

A deterministic distribution has zero covariance. If a diagonal differs,
two words differing at one site suffice. If all diagonals agree, any
two words differing at one site give identical scores, so a discrepant
pair requires at least two varying sites. The search tries singletons
before pairs and breaks ties by site indices. On the reviewed source,
equal masses on `000000000000` and `100000000000` give zero under
either spatial reading and 1/12 under the implementation. Removing just
the final antipodal offset is distinguished by the all-zero word and
`100000100000`. These are exact distributional witnesses. They do
not establish pulse reachability, experimental power or an unbiased
finite-sample covariance estimate.
