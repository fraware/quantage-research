"""Compare the executable Lean model with the production Python estimator."""
from fractions import Fraction
from itertools import combinations, product
import subprocess

from quantage.rydberg_contract import InvalidData, Observable, estimate_from_counts


def cases():
    density = Observable("mean_density", ())
    for n in range(1, 5):
        sites = ("z", "a", "y", "b")[:n]
        outcomes = ["".join(bits) for bits in product("01", repeat=n)]
        observables = [density]
        observables.extend(Observable("site_population", (s,)) for s in sites)
        observables.extend(Observable("pair_coexcitation", pair)
                           for pair in combinations(sites, 2))
        for a, b in product(outcomes, repeat=2):
            counts = {a: 3}
            counts[b] = counts.get(b, 0) + 1
            for obs in observables:
                yield sites, obs, counts
        for obs in observables:
            yield sites, obs, {outcomes[0]: 10**30, outcomes[-1]: 1}
    sites = ("a", "b")
    for counts in ({}, {"00": 0}, {"01": 1, "xx": 0}, {"0": 1}, {"111": 1},
                   {"": 2}, {"02": 1}, {"11": -1}):
        yield sites, density, counts
    for order in ((), ("a", "a"), tuple("abcde")):
        yield order, density, {"1" * len(order): 1}
    yield sites, Observable("site_population", ("x",)), {"00": 1}
    yield sites, Observable("pair_coexcitation", ("a", "a")), {"11": 1}


def compare():
    lines, expected = [], []
    tags = {"mean_density": "d", "site_population": "s", "pair_coexcitation": "p"}
    for sites, obs, counts in cases():
        fields = [",".join(sites) or "-", ",".join((tags[obs.kind], *obs.sites))]
        lines.append(" ".join(fields + [f"{k}:{v}" for k, v in counts.items()]))
        try:
            expected.append(estimate_from_counts(obs, sites, counts))
        except InvalidData:
            expected.append(None)
    if len(expected) != 3373 or expected.count(None) != 13:
        raise ValueError(f"Unexpected corpus: {len(expected)}, {expected.count(None)} rejects")
    proc = subprocess.run(
        ["lean", "-DwarningAsError=true", "--run", "formal/MeasurementRunner.lean"],
        input="\n".join(lines) + "\n", text=True, stdout=subprocess.PIPE, timeout=120,
    )
    if proc.returncode:
        raise RuntimeError(proc.stdout[:2000])
    for line, want, answer in zip(lines, expected, proc.stdout.splitlines(), strict=True):
        got = None if answer == "reject" else Fraction(answer)
        if got != want:
            raise ValueError(f"{line}: Lean {got}, Python {want}")
    print(f"Lean/Python agree on {len(lines)} cases including {expected.count(None)} rejects")


if __name__ == "__main__":
    compare()
