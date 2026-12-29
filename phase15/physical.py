"""Fixed-design zero-word tests for eight-bit readout. No device access."""
import argparse
from fractions import Fraction as F
import json
from math import ceil, isqrt
from pathlib import Path


WORDS = tuple(format(i, "08b") for i in range(256))
ZERO = WORDS[0]
ROOT = Path(__file__).resolve().parents[1]
WITNESS = json.loads((ROOT / "phase13/prep_witness.json").read_text())
P, Q = map(F, (WITNESS["null_upper"], WITNESS["alternative_lower"]))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_pairs(items):
    result = dict(items)
    require(len(items) == len(result), "duplicate JSON key")
    return result


def probability(value):
    require(type(value) in (str, int, F), "use a string for noninteger probabilities")
    p = F(value)
    require(0 <= p <= 1, "probability outside [0,1]")
    return p


def frequency(hist):
    """Treat omitted output labels as zero counts, never as omitted input rows."""
    require(isinstance(hist, dict) and hist.keys() <= set(WORDS), "invalid output label")
    require(all(type(n) is int and n >= 0 for n in hist.values()), "invalid count")
    n = sum(hist.values())
    require(n > 0, "empty histogram")
    return F(hist.get(ZERO, 0), n), n


def sqrt_upper(value):
    """Outward rounding on the 1e-12 lattice using integer arithmetic only."""
    scale = 10**12
    i = isqrt(value.numerator * scale**2 // value.denominator)
    return F(i + int(i*i < value*scale**2), scale)


def assess(science, references, drift):
    """Test both physical classes with fixed independent shots and fixed labels."""
    require(isinstance(references, dict) and references.keys() == set(WORDS),
            "require all 256 reference inputs")
    d = probability(drift)
    s, ns = frequency(science)
    c, nc = frequency(references[ZERO])
    other = [frequency(references[word]) for word in WORDS[1:]]
    lo, hi = min(x for x, _ in other), max(x for x, _ in other)
    nmin = min(n for _, n in other)

    def radius(p):
        return d + sqrt_upper(2 * (F(1, ns) + p*p/nc + (1-p)**2/nmin))

    def region(left, right):
        lower = min(p*c + (1-p)*lo - radius(p) for p in (left, right))
        upper = max(p*c + (1-p)*hi + radius(p) for p in (left, right))
        return max(F(0), lower), min(F(1), upper)

    null, alt = region(F(0), P), region(Q, F(1))
    excluded = [name for name, (l, u) in [('null', null), ('alternative', alt)]
                if not l <= s <= u]
    return dict(observed=s, science_shots=ns, reference_shots=nc+sum(n for _, n in other),
                reference_vacuum=c, leakage_range=[lo, hi], drift=d,
                null_interval=null, alternative_interval=alt, excluded=excluded)


def design(floor, leakage, drift):
    """One reference row plus trusted science envelopes. See PHYSICAL.md."""
    a, b, d = map(probability, (floor, leakage, drift))
    require(a >= b, "science vacuum floor below leakage bound")
    upper = (1-P)*b + P*d
    lower = (Q-P)*a - P*d
    gap = lower - upper
    data = dict(floor=a, leakage=b, drift=d, gap=gap)
    if gap <= 0:
        return data
    ns = ceil(6*(1+P)/gap**2)
    nc = ceil(6*P*(1+P)/gap**2)
    require(6*(F(1, ns) + P**2/nc) <= gap**2, "insufficient design")
    return dict(**data, science=ns, reference=nc, total=ns+nc, threshold=(upper+lower)/2)


def paired(science, reference, floor, leakage, drift):
    plan = design(floor, leakage, drift)
    require("threshold" in plan, "overlapping envelopes")
    s, ns = frequency(science)
    c, nc = frequency(reference)
    require(ns == plan['science'] and nc == plan['reference'], "wrong fixed shot counts")
    score = s-P*c
    return dict(plan=plan, score=score,
                decision="alternative" if score >= plan["threshold"] else "null")


def replay():
    """Deterministic algebra fixtures. These are neither observed nor sampled shots."""
    def hist(z, n):
        return {ZERO:z, WORDS[-1]:n-z}

    n = 10000
    rows = {w:hist(8000 if w==ZERO else (500 if w==WORDS[1] else 0), n)
            for w in WORDS}
    fixtures = {}
    for z, expected in [(4200, ["alternative"]), (4700, []), (5200, ["null"]),
                        (9500, ["null", "alternative"])]:
        result = assess(hist(z, n), rows, '0.005')
        require(result["excluded"] == expected, "fixture regression")
        fixtures[str(z)] = result
    for bad in [{}, {ZERO:True}, {"1":1}, {ZERO:-1}]:
        try:
            frequency(bad)
        except ValueError:
            continue
        raise AssertionError("invalid histogram accepted")
    try:
        assess(hist(1, n), {ZERO:rows[ZERO]}, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("missing reference accepted")
    plans = [design(a, b, d) for a,b in [('0.92','0.05'),('0.80','0.10')]
             for d in ['0','0.005','0.01','0.02']]
    for plan in plans:
        if 'threshold' in plan:
            ns, nc = plan['science'], plan['reference']
            for z,label in [(0,'null'), (ns,'alternative')]:
                result = paired(hist(z, ns), hist(nc, nc), plan['floor'],
                                plan['leakage'], plan['drift'])
                require(result['decision']==label, "paired regression")
    c, b = F(4,5), F(1,10)
    r = (Q-P)*c/(1-P)
    require(0 < r < 1 and P*c+(1-P)*r == Q*c, "hidden row")
    limit = ((Q-P)*c-(1-P)*b)/(2*P)
    require(0 < limit and c+2*limit <= 1, "invalid least favorable channel")
    require(P*(c+2*limit)+(1-P)*b == Q*c, "drift collision")
    collision = dict(reference=c+limit, null_vacuum=c+2*limit, alt_vacuum=c,
                     common_science=Q*c)
    return dict(kind="deterministic arithmetic fixtures only", P=P, Q=Q,
                hidden_leakage=r, drift_limit=limit, collision=collision,
                designs=plans, fixtures=fixtures)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="frozen JSON histogram bundle")
    args = parser.parse_args()
    if args.input:
        bundle = json.loads(args.input.read_text(), object_pairs_hook=unique_pairs)
        mode = bundle.pop("mode")
        result = {"all":assess, "paired":paired}[mode](**bundle)
    else:
        result = replay()
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
