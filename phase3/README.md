# Exact observable identification

The register has n named binary sites. A query supplies a deterministic preparation. A positive correlation on a nonempty support S is one exactly when every site in S is on. The zero set R of a preparation gives the complementary reply [R intersects S]. This is the union-code problem of nonadaptive group testing, with **every** size from 1 to d admissible. Exact separation is stronger than allowing a fraction of collisions. Relevant prior work includes [Aldridge et al.](https://arxiv.org/abs/1410.1826) and [Abasi et al.](https://arxiv.org/abs/1502.04137). No priority claim is made.

## All orders

For n ≥ 2 every separating suite must include each singleton zero set. Distinguish the full support from the support missing site i. The only possible discriminator has just i off. Conversely the n singleton replies are precisely the support indicators. The same lower bound holds on the full-support path of a deterministic adaptive algorithm. At n=1 there is one possible nonempty target and no queries are needed. Density coincides with that target. For n ≥ 2 a singleton-zero row has fractional density, distinct from every Boolean response.

[Lean](../formal/ProbeDesign.lean) encodes masks as predicates on Fin n. Theorems read_support and identify use pointwise equivalence. The definition separates orients each pair by an element of the first support absent from the second. It requires the second support to be inhabited. Necessary and sufficient conditions yield the length bound minimal and its construction optimal. omitted_input exhibits two Boolean functions indistinguishable by any set of queries missing an input. These claims concern noiseless replies, not the experimental apparatus.

## Exact weighted query

Use a histogram with multiplicity 2^i on the singleton-zero row i, for i from 0 to n−1. Its mass is M = 2^n−1. For a normalized exact mean v, the deficit M(1−v) is the binary support mask. The Lean step_value and fingerprint theorems establish the recurrence and injectivity for equal-length Boolean lists. The Python decoder accepts only exact values. Its output is conditional on the promised class. A matching value does not establish membership in the class.

The following counting and number-theoretic arguments are separate from Lean. In any separating integer histogram, no singleton can have zero deficit, since adjoining it to another singleton would then leave that other response unchanged. Every nonempty support therefore has positive integer deficit at most M. There are 2^n−1 supports, proving minimum mass 2^n−1 for one exact query. The same construction separates density. Its deficit M/n is nonintegral. If n divided M, the smallest prime p dividing n would be odd, and the order of 2 modulo p would divide both n and p−1, which are coprime. Order one is impossible. The construction uses n distinct basis rows and exponentially many integer counts. It does not collapse n physical preparations to one shot. Arbitrary precision and bounded errors are different models.

## Lower orders and signed sums

For singletons alone, ceil(log₂ n) rows encode the site index. See [restricted families](SEPARABLE.md) for exact two-body results and bounded higher-order search. For general d a probabilistic existence bound follows by independently including each site in each zero set with probability 1/(d+1). For each i and disjoint target T of size at most d, the probability of including i and excluding T is at least q = (1/(d+1))(d/(d+1))^d. With B = n times the sum of binomial(n−1,j) for 0 ≤ j ≤ min(d,n−1), any m with B(1−q)^m < 1 suffices by the union bound. This stronger disjunctness construction need not be optimal. Singleton rows always give an upper bound n.

For unrestricted real multilinear combinations of degree ≤d including the constant, the exact optimum is D = sum of binomial(n,j) for 0 ≤ j ≤ d. Evaluate on all supports of size at most d. Each value sums coefficients indexed by its subsets. Boolean lattice inversion recovers every coefficient, as in [Marichal and Mathonet](https://arxiv.org/abs/0706.3856). Fewer queries have a nontrivial nullspace, even for deterministic adaptive queries on the zero-function path. This assumes arbitrary coefficients, scalar responses and exact arithmetic. With unrestricted degree it requires 2^n inputs. The Python implementation handles rational coefficients, widths up to 256 and at most 65,536 points. Inversion costs O(nD) dictionary operations. It cannot certify the degree promise.

## Reproduction

Run from the root with Python 3.11+ and the standard library.

```bash
python -m unittest discover -s phase3
python -m phase3.audit
python -m phase3.pair_certificate
```

[Calibration record](../runs/20261223-phase-iii/summary.md) and [prospective external intake](CUSTODY.md). The replay adapter can read development tables. Only the two query functions and width/budget are passed to discovery. This is API separation, not a sandbox.
