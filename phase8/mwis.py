"""Exploratory MWIS diagnostic. The interpreter only sees reviewed, pinned code."""
import argparse
import ast
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
from types import SimpleNamespace
from phase8.blind import SOURCES

PIN = "f54400473601c96fc27c90800b858202438701fc3390fe5bda3a5834980ea5e1"


def reviewed(root):
    raw = (Path(root)/"tutorials"/(SOURCES[0]+".ipynb")).read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("outside the reviewed MWIS source")
    cells = json.loads(raw)["cells"]
    return {i:"".join(cells[i]["source"]) for i in (9,14,21,22,40,41)}


def contract(equation, claim):
    """Match the interaction term and its declared maximum on nonedges."""
    powers = re.findall(r"\\frac\{C_6\}\{\\hbar R_\{kj\}\^(\d+)\}",equation)
    if len(powers)!=2 or powers[0]!=powers[1] or "maximum energy of two non-connected nodes" not in claim:
        raise ValueError("unrecognized power law or domain")
    exponent = int(powers[0])
    if not 1<=exponent<=12:
        raise ValueError("unsupported exponent")
    return exponent


def compare(src):
    """Use the original matrix and loop bounds with exact, unit-coefficient data."""
    exponent = contract(src[14],src[40])
    matrix = ast.literal_eval(ast.parse(src[9]).body[0].value.args[0])
    loop = ast.parse(src[41]).body[1].body[0]
    stop = ast.unparse(loop.iter.args[0])
    if stop not in ("i - 1","i"):
        raise ValueError("unsupported inner range")
    omega = ast.parse(src[41]).body[2].value
    scale = ast.literal_eval(omega.right)
    power = ast.literal_eval(omega.left.right.right)
    if not all(type(v) is int and 1<=v<=12 for v in (scale,power)):
        raise ValueError("unsupported constants")
    pairs = [(i,j) for i in range(len(matrix)) for j in range(i) if matrix[i][j]==0]
    included = [(i,j) for i,j in pairs if j<i-int(stop=="i - 1")]
    if not included:
        raise ValueError("code has empty domain")
    # Two orderings isolate scale and failure of pair coverage independently.
    examples = []
    for x in ((0,1,2,11),(0,1,11,2)):
        required = max(Fraction(1,abs(x[i]-x[j])**exponent) for i,j in pairs)
        observed = max(Fraction(scale,abs(x[i]-x[j])**power) for i,j in included)
        examples.append(dict(x=x,reference=str(required),code=str(observed)))
    return dict(non_edges=pairs,visited=included,exponent=exponent,code_power=power,
                factor=scale,witnesses=examples)


def execute(root,native):
    import numpy as np
    from scipy.optimize import minimize
    from scipy.spatial.distance import euclidean,pdist,squareform
    src = reviewed(root)
    result = compare(src)
    env = dict(np=np,minimize=minimize,squareform=squareform,pdist=pdist,euclidean=euclidean)
    def run(i):
        exec(compile(src[i],f"MWIS cell {i}","exec"),env)
    run(9)
    env["device"] = SimpleNamespace(interaction_coeff=1)
    for example in result["witnesses"]:
        env["reg"] = SimpleNamespace(qubits={f"q{i}":[x,0] for i,x in enumerate(example["x"])})
        run(41)
        np.testing.assert_allclose(env["Omega"],float(Fraction(example["code"])),rtol=1e-12,atol=0)
    if native:
        import pulser
        env.update(pulser=pulser,device=pulser.MockDevice)
        run(21)
        run(22)
        reg = pulser.Register({f"q{i}":xy for i,xy in enumerate(env["coords"])})
        env["reg"] = reg
        pulser.Sequence(reg,pulser.MockDevice)
        run(41)
        strength = [float(pulser.MockDevice.interaction_coeff/
                          euclidean(reg.qubits[f"q{i}"],reg.qubits[f"q{j}"])**result["exponent"])
                    for i,j in result["non_edges"]]
        result["native"] = dict(energies=strength,reference=max(strength),
                                code=float(env["Omega"]),ratio=float(env["Omega"]/max(strength)),
                                coords=env["coords"].tolist(),success=bool(env["res"].success))
    return result


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--native",action="store_true")
    args = parser.parse_args()
    print(json.dumps(execute(args.root,args.native),sort_keys=True))
