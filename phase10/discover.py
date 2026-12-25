"""Static hypothesis generation on untrusted Python. Never import or execute a case."""
import ast
import json
from pathlib import Path
import re
import sys


def name(node):
    if isinstance(node,ast.Attribute):
        return node.attr
    if isinstance(node,ast.Name):
        return node.id
    return ""


def words(node,n):
    """Expand literal binary strings, concatenation and repetition by n."""
    if isinstance(node,ast.Constant) and isinstance(node.value,str):
        return node.value if re.fullmatch("[01]+",node.value) else ""
    if isinstance(node,ast.BinOp):
        if isinstance(node.op,ast.Add):
            a,b = words(node.left,n),words(node.right,n)
            return a+b if a and b and len(a+b)<=n else ""
        if isinstance(node.op,ast.Mult):
            for x,y in ((node.left,node.right),(node.right,node.left)):
                size = getattr(y,"value",None)
                if name(y).lower() in ("n","n_qubits","num_qubits","nqubits","num_qubit"):
                    size = n
                if type(size) is int and 1<=size<=n:
                    return words(x,n)*size
    return ""


def scan(source,n):
    if len(source)>100000:
        return {}, "size"
    try:
        tree = ast.parse(source)
    except (SyntaxError,ValueError,RecursionError):
        return {}, "parse"
    evidence = {}
    def add(key):
        evidence.setdefault(key,set()).add(node.lineno)
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            op = name(node.func).lower()
            if op in ("measure","measure_all","sample","get_counts","counts","probabilities","get_memory"):
                add("basis_readout")
            if op in ("cx","cnot","cz","entangle","controlled_x","ms"):
                add("entangler")
            if op in ("h","hadamard","rx","ry","rz","r","u","u3","phase","phaseshift"):
                add("rotation")
            if op in ("fidelity","state_fidelity","overlap","vdot","inner","trace","density_matrix"):
                add("state_access_or_overlap")
            if op in ("fft","rfft","ifft","fourier_transform"):
                add("spectral")
            if op=="count" and node.args and getattr(node.args[0],"value",None) in ("1",1):
                add("hamming")
            if op=="parity":
                add("parity_call")
            if op in ("get","pop") and node.args:
                key = words(node.args[0],n)
                if len(key)==n:
                    add("lookup/"+key)
        if isinstance(node,ast.Subscript):
            key = words(node.slice,n)
            if len(key)==n:
                add("lookup/"+key)
        if isinstance(node,ast.BinOp):
            if isinstance(node.op,ast.Mod) and getattr(node.right,"value",None)==2:
                add("mod_two")
            if isinstance(node.op,ast.Pow) and ast.unparse(node.left)=="-1":
                add("sign_power")
            if isinstance(node.op,ast.Div):
                add("division")
        if isinstance(node,ast.Constant) and isinstance(node.value,str):
            if len(node.value)==n and re.fullmatch("[01]+",node.value):
                add("binary_literal/"+node.value)
            if re.fullmatch("[IXYZ]+",node.value) and len(node.value)==n:
                add("pauli/"+node.value)
    return {k:sorted(v) for k,v in sorted(evidence.items())},None


def analyze(case):
    n = case["n"]
    if type(n) is not int or not 1<=n<=128:
        raise ValueError("invalid width")
    source = case["source"]
    lex = sorted(set(re.findall(r"\b(?:parity|fidelity|ghz|coherence|counts|cat|population)\b",source.lower())))
    ev,error = scan(source,n)
    out = dict(id=case["id"],lexical=lex,evidence=ev,error=error,
               hypotheses=[],decision="abstain")
    if error:
        return out
    keys = [k.split("/")[1] for k in ev if k.startswith("lookup/")]
    flip = lambda a: a.translate(str.maketrans("01","10"))
    pairs = sorted((a,flip(a)) for a in keys if a<flip(a) and flip(a) in keys)
    target = case["target"]
    if target is None and len(pairs)==1:
        target = pairs[0][0]
    if pairs:
        out["paired_accesses"] = pairs
        out["hypotheses"].append("complementary populations")
    if ("hamming" in ev and ("mod_two" in ev or "sign_power" in ev)) or "parity_call" in ev:
        out["hypotheses"].append("parity")
    if "state_access_or_overlap" in ev:
        out["hypotheses"].append("state-level comparison")
    if "spectral" in ev:
        out["hypotheses"].append("frequency selection")
    if "rotation" in ev and "entangler" in ev:
        out["hypotheses"].append("coherent preparation or analysis")
    if target is None or len(target)!=n or not re.fullmatch("[01]+",target):
        return out
    other = flip(target)
    out["if_phase_zero_target"] = dict(words=[target,other],
        same_z_law=["even cat","odd cat","equal incoherent mixture"],
        fidelities=[1,0,.5],test="compare X parity after verified preparation",
        check="inspect final basis and any intervening decoder")
    if n>=2 and 0<target.count("1")<n:
        # Search for a distinct, equal-charge complement orbit under shared axes.
        for i in range(n):
            for j in range(i):
                if target[i]!=target[j]:
                    b=list(target)
                    b[i],b[j]=b[j],b[i]
                    word="".join(b)
                    if word!=other:
                        out["shared_axis_collision"]=[word,flip(word)]
                        return out
    return out


if __name__=="__main__":
    print(json.dumps([analyze(x) for x in json.loads(Path(sys.argv[1]).read_text())],indent=2))
