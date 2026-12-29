"""Dense independent channel calculation and finite regression campaign."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import random
import numpy as np
from phase11.circuits import diagnose
from phase12.readout import analyze, predict

ROOT = Path(__file__).resolve().parents[1]
I, X, Z = np.eye(2), np.array([[0,1],[1,0]]), np.diag([1,-1])
Y = 1j*X@Z
LOCAL = dict(h=(X+Z)/np.sqrt(2), s=np.diag([1,1j]), sdg=np.diag([1,-1j]),
             id=I, x=X, y=Y, z=Z)


def tensor(n, factors):
    result = np.ones((1,1))
    for k in reversed(range(n)):
        result = np.kron(result, factors.get(k, I))
    return result


def density(n, gates, rates):
    state = np.zeros((2**n,2**n), complex)
    state[0,0] = 1
    for (op,i,*tail), rate in zip(gates, rates, strict=True):
        if not tail:
            u = tensor(n, {i:LOCAL[op]})
        elif op == "swap":
            u = sum(tensor(n,{i:p,tail[0]:p}) for p in (I,X,Y,Z))/2
        else:
            u = tensor(n,{i:(I+Z)/2}) + tensor(n,{i:(I-Z)/2,tail[0]:Z if op=="cz" else X})
        state = u@state@u.conj().T
        if rate:
            mixed = state
            for site in [i]+tail:
                axis = n-1-site
                pair = np.moveaxis(mixed.reshape((2,)*(2*n)), (axis,n+axis), (0,1))
                marginal = (pair[0,0]+pair[1,1])/2
                blank = np.zeros_like(pair)
                blank[0,0] = blank[1,1] = marginal
                mixed = np.moveaxis(blank,(0,1),(axis,n+axis)).reshape(state.shape)
            state = (1-float(rate))*state + float(rate)*mixed
    np.testing.assert_allclose(np.trace(state),1,rtol=0,atol=2e-12)
    return state


def check(n, gates, rates, answer):
    a = density(n,gates,[0]*len(gates))
    delta = density(n,gates,rates)-a
    tv = np.abs(np.diag(delta)).sum()/2
    assert abs(tv-float(F(answer["tv_z"]))) < 2e-12
    assert bool(np.ptp(a.diagonal().real)<1e-12) == answer["uniform_z"]
    # Contract each matrix index pair independently with I, X, Y, Z.
    axes = list(itertools.chain.from_iterable((i,n+i) for i in reversed(range(n))))
    table = delta.reshape((2,)*(2*n)).transpose(axes).reshape((4,)*n)
    change = np.stack([m.T.ravel() for m in (I,X,Y,Z)])
    for i in range(n):
        table = np.moveaxis(np.tensordot(change,table,axes=(1,i)),0,i)
    assert np.abs(table.imag).max() < 2e-12
    gaps = abs(table.real)/2
    keys = np.argwhere(gaps>1e-11)
    probe = answer["probe"]
    if not len(keys):
        assert probe is None
        return
    costs = ((keys==1)|(keys==2)).sum(axis=1)
    assert probe["axes_changed"] == int(costs.min())
    best = max(gaps[tuple(k)] for k in keys[costs==costs.min()])
    found = gaps[tuple("IXYZ".index(x) for x in probe["parity"])]
    assert abs(found-best)<2e-12 and abs(found-float(F(probe["event_gap"])))<2e-12


def run():
    rng = random.Random(271226)
    controls = 0
    for n in range(2,6):
        for _ in range(40):
            gates, rates = [], []
            for _ in range(rng.randint(1,16)):
                op = rng.choice([*LOCAL,"cx","cz","swap"])
                gates.append((op,*rng.sample(range(n),1 if op in LOCAL else 2)))
                rates.append(rng.choice([F(0),F(1,20),F(1,10),F(1)]))
            check(n,gates,rates,analyze(n,gates,rates))
            controls += 1
    # Tests for each possible nonempty minimum, using one terminal phase
    # coherence damped by a local channel before ideal fan-out.
    for n in range(2,8):
        gates = [("h",0)]+[("cx",0,i) for i in range(1,n)]
        # Depolarization after H preserves the two equal populations.
        rates = [F(1,10)]+[F(0)]*(n-1)
        out = analyze(n,gates,rates)
        check(n,gates,rates,out)
        assert out["tv_z"]=="0" and out["probe"]["axes_changed"]==n
    data = json.loads((ROOT/"phase11/gates.json").read_text())
    original = json.loads((ROOT/"phase11/fresh.json").read_text())[1]
    result = {}
    for item in data+[dict(original,id=f"R02-{n}",n=n) for n in (2,3)]:
        n = item["n"]
        reports = []
        for case in diagnose(item)["cases"]:
            if case["bindings"].get("entangle") is False:
                continue
            gates = case["gates"]
            rates = [F(len(g)-1,20) for g in gates]
            answer = analyze(n,gates)
            check(n,gates,rates,answer)
            reports.append(answer)
        result[item["id"]] = reports
    examples = json.loads((ROOT/"phase12/examples.json").read_text())
    fresh = list(predict(examples))
    for row in fresh:
        if "abstain" not in row:
            check(row["n"],row["gates"],[F(len(g)-1,20) for g in row["gates"]],row)
    return dict(random=controls,fanout=6,development=result,transfer=fresh)


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
