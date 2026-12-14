# P2-RYD native observable handoff: development witness

This is a bounded **data-only handoff check** for the first integration milestone from
[upstream issue #2](https://github.com/karimelhoudaigui/quantage-research/issues/2).
It does **not** import a Pasqal toolkit candidate or execute its Python callback.
It does **not** establish native toolkit acceptance, reliability, physical validity,
or a prospective agent result.

## Boundary under test

The pinned Pasqal Neutral Atom Toolkit (audited at
`pasqal-io/agent-marketplace@ee644ccf3cd2d854a354695291efc5228b4b4ccb`)
defines a builder plus `compute_observable(counts)`. Its local runner imports that
Python module and evaluates the callback on result counts. The established
QuantAge contract instead names a site-aware declarative observable.

An independent worker should eventually hand over:

1. The unchanged, effective Pulser 1.9.0 abstract JSON export.
2. The untouched callback source bytes and their SHA-256 digest.
3. The actual register-ID order, explicitly stated bitstring convention,
   and recorded outputs from calling the native callback on frozen test counts.
4. The native workflow's checks and their applicability, **reported separately**
   from QuantAge's supplied-contract comparison.

`quantage.rydberg_handoff.audit_callback_trace` checks (1) with the existing
reference verifier, compares (2) and (3) against the supplied bytes and SDK
register order, and compares callback outputs to the independent exact
`estimate_from_counts` reference. It never imports or evaluates callback
source. Every evidence input is hashed.

The challenge covers all `2**N` pure outcomes plus an asymmetric two-outcome
mixture, where `1 <= N <= 4`. The latter distinguishes some wrong-site
implementations that agree on all-zero and all-one counts. A permuted register
is scored in its own declared order rather than sorted by site names.

A valid trace receives `MATCHED_PROBES` or `MISMATCHED_PROBES` according to
the declared 1e-12 tolerance. Missing, rebinding or malformed evidence
receives `UNRESOLVED`. Reported decimals are limited to 64 coefficient digits
and an absolute stored exponent of 128 before exact rational conversion;
out-of-profile numeric representations are unresolved rather than rounded.
The limits preserve the exact comparison at the declared tolerance and bound
allocation in this conversion. Even a passing probe suite is **not a proof of
arbitrary callback correctness**, and SHA-256 binds bytes only: a dishonest
producer could fabricate reports. There is deliberately no `native GO`
or `native FALSE ACCEPTANCE` field. The recorded native acceptance status
is `NOT_EVALUATED` until a separate, controlled runner qualifies that evidence.

## Verified development tests

`tests/test_rydberg_handoff.py` uses existing public P2-RYD-02 fixtures.
All callback invocations are of explicitly authored, trusted test functions:
the code under `callback_source` is never imported. Tests check that
correct pair evaluation agrees on all nine three-atom probes, register
permutation preserves the named observable, a wrong pair produces real
disagreements, digests and register conventions cannot silently be swapped,
and a known timing-drift case is not scored as callback evidence.

CI installs pinned local Pulser, NumPy, SciPy and QuTiP versions. It executes
development fixtures only. There are no model calls, QPU jobs, new holdouts,
native toolkit executions, or performance claims.

## Next dependency: trusted native capture

A separate small PR must qualify a controlled worker for a *trusted*
pinned toolkit example, proving the exported sequence is exactly the one
evaluated by the native workflow. For **agent-generated** Python, that worker
needs a measured isolation boundary with no network, credentials, protected
gold or writable workspace, enforced CPU/memory/wall limits, and immutable
artifacts and callable identity. Capture native acceptance, counterexamples
and provenance before considering the proposed paired P/Q experiment.

The known C23 corpus is public and does not qualify as a confidential holdout.
