"""Exploratory source-bound counterexample synthesis, after reference exposure.

Only the displayed arithmetic fragments are interpreted. No eval, imports
from examples, arbitrary attributes or dynamic calls. Numeric bindings for
the upstream measurement routines are explicit assumptions.
"""
import ast
import cmath
from hashlib import sha256
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent


def scalar(node, env):
    """Interpret a bounded numeric expression with a fixed set of functions."""
    if isinstance(node,ast.Constant) and type(node.value) in (int,float,complex):
        return node.value
    if isinstance(node,ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
        return -scalar(node.operand,env)
    if isinstance(node,ast.BinOp):
        a,b = scalar(node.left,env),scalar(node.right,env)
        if isinstance(node.op,ast.Add):
            return a+b
        if isinstance(node.op,ast.Sub):
            return a-b
        if isinstance(node.op,ast.Mult):
            return a*b
        if isinstance(node.op,ast.Div):
            return a/b
    if ast.unparse(node)=="math.pi":
        return np.pi
    if isinstance(node,ast.Call) and len(node.args)==1 and not node.keywords:
        f = {"cmath.exp":cmath.exp,"abs":abs}.get(ast.unparse(node.func))
        if f:
            return f(scalar(node.args[0],env))
    raise ValueError(ast.dump(node))


def fragments(cases):
    """Locate return fields and the two generator bodies under reviewed bindings."""
    def tree(key):
        raw = next(c["source"] for c in cases if c["id"]==key)
        if sha256(raw.encode()).hexdigest() not in (HERE/"references.md").read_text():
            raise ValueError("unreviewed fragment")
        return ast.parse(raw)
    def field(t,label):
        result = [v for obj in ast.walk(t) if isinstance(obj,ast.Dict)
                  for k,v in zip(obj.keys,obj.values) if isinstance(k,ast.Constant) and k.value==label]
        if len(result)!=1:
            raise ValueError(label)
        return result[0]
    eight,nine = tree("X08"),tree("X09")
    assignments = {obj.targets[0].id:obj.value for obj in ast.walk(nine)
                   if isinstance(obj,ast.Assign) and isinstance(obj.targets[0],ast.Name)}
    phases, = [e.elt for e in ast.walk(nine) if isinstance(e,ast.ListComp)]
    term = assignments["s"].args[0].elt
    return field(eight,"fidelity_lower_bound"),phases,term,assignments["c"],field(nine,"fidelity")


def from_source(parts,n,population,parity,k=8):
    lower,angle,term,mag,score = parts
    x = scalar(lower,dict(pop=population,par=parity(0)))
    s = 0j
    for j in range(k):
        env = dict(n=n,k=k,j=j)
        env["par"] = parity(scalar(angle,env))
        s += scalar(term,env)
    c = scalar(mag,dict(s=s,k=k))
    return x,scalar(score,dict(pop=population,c=c))


def parity_matrix(n,t):
    axis = np.array([[0,np.exp(-1j*t)],[np.exp(1j*t),0]])
    a = np.ones((1,1))
    for _ in range(n):
        a = np.kron(a,axis)
    return a


def evaluate(psi,parts):
    n = len(psi).bit_length()-1
    mass = abs(psi[0])**2+abs(psi[-1])**2
    exact = abs(psi[0]+psi[-1])**2/2
    best_phase = mass/2 + abs(psi[0]*psi[-1])
    freq = n-2*np.array([i.bit_count() for i in range(len(psi))])
    cross = psi*psi[::-1].conj()
    def parity(t):
        value = (cross@np.exp(1j*t*freq)).real
        np.testing.assert_allclose(value,psi.conj()@parity_matrix(n,t)@psi,atol=1e-12,rtol=0)
        return value
    low,fit = from_source(parts,n,mass,parity)
    # Opposite complement blocks contribute at most half the leaked mass.
    safe = max(0.,mass+(parity(0)-1)/2)
    angles = np.arange(n+1)*np.pi/(n+1)
    c = np.mean([parity(t)*np.exp(-1j*n*t) for t in angles])
    fixed,optimized = mass/2+c.real,mass/2+abs(c)
    np.testing.assert_allclose([fixed,optimized],[exact,best_phase],atol=1e-12,rtol=0)
    if safe>exact+1e-12:
        raise ValueError("invalid lower bound")
    return dict(mass=mass,fixed=exact,optimized=best_phase,X08=low,X09=fit,
                corrected_lower=safe,corrected_fixed=fixed,corrected_optimal=optimized)


def cat(n,phase=1):
    v = np.zeros(2**n,complex)
    v[0],v[-1] = 1,phase
    return v/np.sqrt(2)


def main():
    parts = fragments(json.loads((HERE/"challenge.json").read_text()))
    results = []
    # Enumerate tensor products across every contiguous bipartition in a
    # small stabilizer family. This certifies biseparability by construction.
    for n in range(2,6):
        for split in range(1,n):
            for i in range(4):
                for j in range(4):
                    v = np.kron(cat(split,1j**i),cat(n-split,1j**j))
                    scores = evaluate(v,parts)
                    results.append(dict(n=n,split=split,i=i,j=j,**scores))
    # Global phase, leakage, complex amplitudes and negative controls.
    rng = np.random.default_rng(10899)
    for n in range(2,6):
        for _ in range(16):
            v = rng.normal(size=2**n)+1j*rng.normal(size=2**n)
            evaluate(v/np.linalg.norm(v),parts)
    return dict(expressions=[ast.unparse(p) for p in parts],
                controls=[evaluate(cat(3,x),parts) for x in (1,-1,1j)],
                tested=len(results),random_repair_checks=64,
                exceeds_half={k:sum(bool(row[k]>.5+1e-10) for row in results) for k in ("X08","X09")},
                results=results)


if __name__=="__main__":
    print(json.dumps(main(),indent=2))
