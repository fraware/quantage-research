"""Fresh bindings and negative controls for bounded pair-domain inference."""
from fractions import Fraction
import unittest

from phase9.semantic import (Unsupported, compare, formulas, python_laws, restrict,
                             scan, vector_laws, witness)

GRAPH = [[1,0,1],[0,2,0],[1,0,3]]
MATH = r"$$ U=\sum_{a=1}^N\sum_{z<a}\frac{C_6}{\hbar R_{az}^6} $$"
SCOPE = "Maximum interaction between two non-connected atoms"
BODY = """bag = []
for r in range(len(G)):
    for c in range(r):
        if G[c,r] == 0:
            bag.append(euclidean(coord[c],coord[r]))
freq = instrument.interaction_coeff * min(bag)**(-6)
"""


def code(text):
    [(symbol,law)] = python_laws(text,GRAPH,"G")
    return law


def math(tex=MATH,scope=SCOPE):
    [field] = formulas(tex,3)
    return restrict(field,scope,GRAPH)


class Semantic(unittest.TestCase):
    def test_equivalent_forms(self):
        target = math()
        self.assertEqual(target.pairs,((0,1),(1,2)))
        self.assertEqual(target,code(BODY))
        self.assertEqual(target,math(MATH.replace("z<a","z>a")))
        self.assertEqual(target,code(BODY.replace("coord[c],coord[r]","coord[r],coord[c]")))
        self.assertEqual(target,code(BODY.replace("* min(bag)**(-6)", "/ np.min(bag)**6")))
        self.assertEqual(target.apply((0,10,7)),Fraction(1,729))

    def test_mutations(self):
        expected = math()
        for old,new,field in [("==","!=","pairs"),("(-6)","(-3)","power"),
                              ("min(","max(","reduce"),(" * min"," / 7 * min","scale")]:
            self.assertEqual(compare(expected,code(BODY.replace(old,new))),[field])
        self.assertEqual(compare(expected,math(MATH.replace("C_6","C_3"))),["coefficient"])
        self.assertEqual(compare(expected,math(MATH.replace(r"\hbar",""))),["hbar"])
        self.assertEqual(math(scope=SCOPE.replace("Maximum","Minimum")),
                         code(BODY.replace("min(","max(")))

    def test_witness(self):
        altered = code(BODY.replace("range(len(G))","range(2,len(G))"))
        self.assertEqual(altered.pairs,((1,2),))
        proof = witness(math(),altered,len(GRAPH))
        self.assertNotEqual(proof["normalized"][0],proof["normalized"][1])

    def test_dangerous_inputs(self):
        for old,new in [("range(r)","range(r+5)"),("==","<"),("G[c,r]","H[c,r]"),
                        ("(-6)","6"),("min(bag)","min(other)"),("min(bag)","custom(bag)"),
                        ("coord[c]","coord[r]"),("euclidean","cityblock")]:
            with self.assertRaises(Unsupported):
                code(BODY.replace(old,new))
        with self.assertRaises(Unsupported):
            restrict(math(),SCOPE,[[1,2,3],[0,1,1],[0,0,1]])
        with self.assertRaises(Unsupported):
            math().apply([0,0,1])
        self.assertEqual(list(formulas(MATH.replace("z<a","z=a"),3)),[])

    def test_vector_field(self):
        src = "pair = squareform(device.interaction_coeff / pdist(sites)**6)/8"
        [(_,law)] = vector_laws(src,GRAPH)
        self.assertEqual(law.scale,Fraction(1,8))
        self.assertEqual(len(law.pairs),3)
        self.assertEqual(list(vector_laws(src.replace("(sites)","(sites,'cosine')"),GRAPH)),[])

    def test_discovery_ignores_outputs_and_positions(self):
        cells = [dict(cell_type=k,source=[v]) for k,v in [
            ("code","G=np.array("+repr(GRAPH)+")"),("markdown",SCOPE),
            ("markdown",MATH),("code",BODY),("code","raise SystemExit()")]]
        cells[0]["outputs"] = [{"text":BODY}]
        for seq in (cells,cells[::-1]):
            result = scan(seq)
            self.assertEqual(len(result["candidates"]),1)
            self.assertEqual(result["candidates"][0]["differences"],[])
            self.assertEqual(result["decision"],"review")
        self.assertEqual(scan(cells[:3])["decision"],"abstain")


class Statistics(unittest.TestCase):
    def test_domain_and_function(self):
        from phase9.statistic import analyze
        grid = "M=np.array([[-1,4],[4,-1]])"
        def extract(phrase,expr):
            return analyze([dict(cell_type=kind,source=[text]) for kind,text in [
                ("markdown",phrase),("code",grid),("code",expr)]])
        [a] = extract("mean of entries of M","a=np.median(M[M > 0].flatten())")
        self.assertEqual(a["omitted"],[(0,0),(1,1)])
        self.assertEqual(a["declared"]["value"],1.5)
        self.assertEqual(a["implementation"]["value"],4)
        [a] = extract("maximum of positive values of M","b=np.max(M[M >= 1])")
        self.assertEqual(a["declared"],a["implementation"])
        for src in ("np.mean(M[Z>0])","np.mean(M,axis=1)","np.median(M[M>9])"):
            self.assertEqual(extract("mean of entries of M","a="+src),[])


def replay(root):
    """Separate test oracle. Only reviewed cells on the two exact pins can run."""
    from hashlib import sha256
    import json
    from types import SimpleNamespace
    import numpy as np
    from scipy.spatial.distance import euclidean, pdist, squareform
    from phase9.statistic import analyze
    pins = {
        "QUBO": ("e5a5e19f9cead0c5daa1d3d6b3ba7d2c6ebc6a38954cd44385b7772b3fe85552",6,18,31),
        "MWIS": ("f54400473601c96fc27c90800b858202438701fc3390fe5bda3a5834980ea5e1",9,21,41),
    }
    for task,(pin,gi,fi,oi) in pins.items():
        src = (root/"tutorials"/"applications"/f"QAA to solve a {task} problem.ipynb").read_bytes()
        if sha256(src).hexdigest()!=pin:
            raise ValueError("unreviewed source")
        cells = json.loads(src)["cells"]
        found = scan(cells)
        [field] = found["fields"]
        env = dict(np=np,euclidean=euclidean,pdist=pdist,squareform=squareform,
                   device=SimpleNamespace(interaction_coeff=1))
        def run(i):
            exec("from __future__ import annotations\n"+"".join(cells[i]["source"]),env)
        run(gi)
        run(fi)
        graph = env["Q"]
        law = field["observed"]
        for offset in range(3):
            positions = np.array([(i,i*i+offset*i) for i in range(len(graph))],dtype=float)
            mat = np.zeros_like(graph,dtype=float)
            for i,j in law["pairs"]:
                dist = np.linalg.norm(positions[i]-positions[j])
                mat[i,j] = mat[j,i] = float(Fraction(law["scale"]))/dist**law["power"]
            measured = env["evaluate_mapping"](positions,graph,env["device"])
            np.testing.assert_allclose(measured,np.linalg.norm(mat-graph),atol=1e-12,rtol=0)
        if task=="MWIS":
            [candidate] = found["candidates"]
            proof = candidate["witness"]
            env["reg"] = SimpleNamespace(qubits={f"q{i}":[x,0] for i,x in enumerate(proof["coordinates"])})
            run(oi)
            np.testing.assert_allclose(env[candidate["output"]],float(Fraction(proof["observed"])),
                                       atol=1e-14,rtol=0)
        else:
            [issue] = analyze(cells)
            run(oi)
            np.testing.assert_allclose([np.median(graph),env[issue["target"]]],
                                       [issue["declared"]["value"],issue["implementation"]["value"]])


if __name__=="__main__":
    from pathlib import Path
    import sys
    replay(Path(sys.argv[1]))
    print("Both pinned mappings, masked median and generated pair witness reproduced.")
