"""Exact contrasts for gate-local depolarization in small Clifford circuits.

Bit zero is least significant. Strings below are in site order, low to high.
The input is data, never executed. No compilation or readout gate noise.
"""
from fractions import Fraction
import json
from pathlib import Path
import re
import sys
from phase11.circuits import backward


def parse(source):
    """Strict subset of valid OpenQASM 2 with terminal full Z measurement."""
    raw = re.sub(r"//[^\n]*", "", source).strip()
    if not raw.endswith(";"):
        raise ValueError("missing terminator")
    lines = [" ".join(s.split()) for s in raw[:-1].split(";")]
    if lines[:2] != ["OPENQASM 2.0", 'include "qelib1.inc"']:
        raise ValueError("header")
    regs, gates, measured = {}, [], {}
    for line in lines[2:]:
        decl = re.fullmatch(r"([qc])reg ([a-z]\w*)\s*\[\s*([1-9]\d*)\s*\]", line)
        if decl:
            kind, key, size = decl.groups()
            if gates or measured or kind in regs or any(key == v[0] for v in regs.values()):
                raise ValueError("registers")
            regs[kind] = key, int(size)
            continue
        if "q" not in regs:
            raise ValueError("missing qubits")
        q, n = regs["q"]
        if not 2 <= n <= 7:
            raise ValueError("width")
        def loc(s, reg):
            name, width = regs[reg]
            m = re.fullmatch(name+r"\[(\d+)\]", s)
            if not m or int(m[1]) >= width:
                raise ValueError("index")
            return int(m[1])
        op, _, args = line.partition(" ")
        args = args.replace(" ", "")
        if op == "measure" and "c" in regs:
            left, right = args.split("->")
            c, size = regs["c"]
            if (left, right) == (q, c) and size == n and not measured:
                measured = dict(enumerate(range(n)))
            else:
                i, j = loc(left, "q"), loc(right, "c")
                if i in measured or j in measured.values():
                    raise ValueError("repeated measurement")
                measured[i] = j
        elif op == "barrier":
            for arg in args.split(","):
                if arg != q:
                    loc(arg, "q")
        elif not measured and op in {"h","x","y","z","s","sdg","id","cx","cz","swap"}:
            arity = 2 if op in {"cx","cz","swap"} else 1
            if args == q and arity == 1:
                gates.extend((op, i) for i in range(n))
            else:
                operands = tuple(loc(a, "q") for a in args.split(","))
                if len(set(operands)) != len(operands) or len(operands) != arity:
                    raise ValueError("gate operands")
                gates.append((op, *operands))
        else:
            raise ValueError("unsupported operation")
    if not gates or len(gates) > 128 or len(measured) != regs["q"][1]:
        raise ValueError("need bounded gates and complete measurement")
    return n, gates, measured


def analyze(n, gates, rates=None):
    """Minimize changed axes, then maximize the single parity gap."""
    if not 2 <= n <= 9 or not gates or len(gates) > 128:
        raise ValueError("circuit size")
    if rates is None:
        rates = [Fraction(len(g)-1, 20) for g in gates]
    if len(rates) != len(gates) or any(type(p) is not Fraction or not 0 <= p <= 1 for p in rates):
        raise ValueError("need one exact rate in [0,1] per gate")
    masks = []
    for op, *wires in gates:
        if (op not in {"h","x","y","z","s","sdg","id","cx","cnot","cz","swap"}
                or len(wires) != (2 if op in {"cx","cnot","cz","swap"} else 1)
                or len(wires) != len(set(wires)) or any(type(i) is not int or not 0 <= i < n for i in wires)):
            raise ValueError("gate")
        masks.append(sum(1 << i for i in wires))
    diagonal, best = [], None
    for x in range(1 << n):
        if best and x.bit_count() > best[0]:
            continue
        for z in range(1 << n):
            u, v, hits = x, z, []
            for j in reversed(range(len(gates))):
                if (u | v) & masks[j] and rates[j]:
                    hits.append(j)
                u, v = backward(gates[j], u, v)
            if u:
                continue
            ratio = Fraction(1)
            for j in hits:
                ratio *= 1 - rates[j]
            if not x:
                diagonal.append(ratio)
            if hits:
                candidate = x.bit_count(), ratio, x, z, hits[::-1]
                if best is None or candidate < best:
                    best = candidate
    result = dict(uniform_z=len(diagonal)==1,
                  tv_z=str(1-sum(diagonal)/len(diagonal)), probe=None)
    if best:
        cost, ratio, x, z, hits = best
        word = "".join("IXZY"[((x >> i)&1)+2*((z >> i)&1)] for i in range(n))
        result["probe"] = dict(axes_changed=cost, parity=word, locations=hits,
                               event_gap=str((1-ratio)/2))
    return result


def predict(rows):
    for row in rows:
        try:
            n, gates, mapping = parse(row["source"])
        except ValueError as exc:
            yield dict(id=row["id"], abstain=str(exc))
            continue
        yield dict(id=row["id"], n=n, gates=gates, measurement=mapping, **analyze(n,gates))


if __name__ == "__main__":
    print(json.dumps(list(predict(json.loads(Path(sys.argv[1]).read_text()))), indent=2))
