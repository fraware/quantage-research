"""Integrity, calibration and source-binding regressions independent of selection."""
import hashlib
import json
from pathlib import Path
from math import exp, log
from fractions import Fraction as F
from scipy.stats import binomtest
from phase13.extract import scan
from phase13.questions import inspect

HERE = Path(__file__).parent
RUN = HERE.parent/"runs/20261227-phase-xiii"


def require(condition):
    if not condition:
        raise ArithmeticError("audit failed")


def main():
    for src, inventory in [("examples","SOURCES"),("second","SECOND")]:
        rows = json.loads((HERE/(src+".json")).read_text())
        notes = (HERE/(inventory+".md")).read_text()
        require(len({x["id"] for x in rows})==len(rows)==8)
        for row in rows:
            require(hashlib.sha256(row["source"].encode()).hexdigest() in notes)
    # Independent calculation with ordinary logarithms and explicit detector rows.
    x = json.loads((HERE/"prep_witness.json").read_text())
    w0, w1 = F(95,94), F(-5,94)
    require((99*w0+w1)/100==1 and (5*w0+95*w1)/100==0)
    scores = [w0**(8-j)*w1**j for j in range(9)]
    transform = lambda v: float((F(v)-min(scores))/(max(scores)-min(scores)))
    t = transform(x["threshold"])
    p,q = [transform(x[k]) for k in ("null_upper","alternative_lower")]
    exponents = [x["shots"]*(t*log(t/y)+(1-t)*log((1-t)/(1-y))) for y in (p,q)]
    require(min(exponents)>=x["chernoff_1200_lower_millionths"]/1e6>3)
    # A matched syntactic control for missing sweep-variable use.
    def questions(body):
        return inspect(dict(id="test",source=body))["questions"]
    loop = "for tau in grid:\n    qc.delay(5,0)\n    sim.run(qc)\ncurve_fit(f,grid,observations)"
    require(len(questions(loop))==1 and not questions(loop.replace("(5,","(tau,")))
    src = "e=depolarizing_error(p,1)\nm.add_all_qubit_quantum_error(e,['cx'])"
    require(len(questions(src))==1 and not questions(src.replace("p,1","p,2")))
    # Literal counterfactuals on the accepted example. Distinguish exposure
    # of the uncompiled circuit from assertions about actual transpilation.
    case = json.loads((HERE/"examples.json").read_text())[6]
    require(case["id"]=="A07")
    original = scan(case)["hypotheses"][0]
    off = scan(dict(case,source=case["source"].replace("0.01, 2","0., 2")))["hypotheses"][0]
    require(original["tv_z"]=="1/200" and off["tv_z"]=="0")
    null = json.loads((RUN/"null.json").read_text())
    interval = binomtest(null["flags"],null["replicates"]).proportion_ci()
    print(json.dumps(dict(detector_exponents=exponents,tail_bounds=[exp(-e) for e in exponents],
                          null_flag_95=list(interval)),indent=2))


if __name__=="__main__":
    main()
