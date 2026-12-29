# Phase XIX reproducibility

Run from the repository root with Python 3.12. The LP proposal uses SciPy. Environment versions are captured by the native CI job. Only the source shuffle uses randomness, seeded with 1919. Archived observer expressions and comments are data. Code from reviewed implementations is never imported. No paid calls, credentials or hardware are needed.

    sha256sum -c runs/20261229-phase-xix/freeze.sha256
    for m in review audit pairs robust physical; do
      python -m xix.$m | diff xix/$m.json - || exit 1
    done
    python -m xix.parity | diff xix/parity.txt -
    python -m xix.verify
    python -m xix.compression
    python -m xix.limit > /tmp/limit-replay.json
    python -m xix.generate | diff formal/AllCopies.lean -
    python -m phase15.custody selftest
    python scripts/check.py

Run the [Lean workflow](../.github/workflows/phase11.yml) in dependency order. The generator expands integer certificate words into proofs by addition of induction hypotheses. It is outside the trusted base for the resulting theorem. Inspect the printed axioms and the exact definitions. The interpretation in terms of physical preparations assumes ideal Born probabilities. No continuous Hilbert space or experimental fidelity theorem follows from this finite model.

## Conditional risk

The [eight scenarios](robust.json) retain the menu, prior weights, probabilities, horizon, optimal first action, fixed schedule, three risks and identifiability threshold. [robust.py](robust.py) solves the nominal Bellman recursion, enumerates every fixed multiset and evaluates the resulting deterministic adaptive tree against conditional TV uncertainty, including zero-likelihood histories. Nominal ties go to the lexicographically first setting and lowest label index. All rows and risks use exact arithmetic. Work grows exponentially with the horizon and action count. The flip is a common bit complement **after** measurement on a three-site register. Preparation replacement by D is redrawn per shot. The truth is the intended source label, held fixed throughout the experiment.

For every scenario the nominal causal risk lower-bounds the worst risk for that policy. The latter is bounded above by 1−(1−nominal)(1−ε)^h if a per-step coupling preserves every nominal branch with conditional probability at least 1−ε. TV alone gives the more general upper bound nominal + 1−(1−ε)^h by coupling until first disagreement. Use only this latter check under TV alone. Strict advantage follows when the worst causal value lies below the nominal fixed optimum because nature may choose the nominal law. No minimax optimality is inferred for the chosen noisy tree.

The [general theorem](GENERAL.md) concerns limits under arbitrary history-dependent row selection and private terminal randomization. Solver-specific witnesses are revalidated by an [independent rational checker](verify.py). The verification includes 4,800 finite backup comparisons. [Hardware analysis](HARDWARE.md) addresses a distinct conditional marginal model. The six channel checks in parity.py stress both sides of the loss-of-information threshold.

## Screening

[Internal review](REVIEW.md) records the failed gate. [Source digests](review.json) reproduce reader positions. The reader responses themselves are archived observations, not deterministic products of rerunning models. The [custody protocol](../phase15/CUSTODY.md) remains in force. A successful schema test supplies no outcomes.
