"""Generate conditional counterexamples and separate review-only questions."""
import ast
from fractions import Fraction as F
import json
from pathlib import Path
import re
import sys
from phase13.questions import inspect
from phase14.machine import Machine, LogTime, need, Return
from phase14.phase import traces

UNSUPPORTED=(TypeError,KeyError,AttributeError,ArithmeticError,IndexError,ValueError,RecursionError,Return)


def functions(node):
    return {f.name:f for f in node.body if isinstance(f,ast.FunctionDef)}


def paired(cls):
    """Match method pairs by declared analytic prefix and enumerate enum branches."""
    funcs=functions(cls)
    if "__init__" not in funcs:
        return
    init=funcs["__init__"]
    params=[x.arg for x in init.args.args[1:]]
    enums=sorted({ast.unparse(x) for x in ast.walk(cls) if isinstance(x,ast.Attribute)
                  and x.attr.isupper() and isinstance(x.value,ast.Name) and x.value.id not in {"self","cls"}})
    for name in funcs:
        other=re.sub(r"^(analytical|theoretical|expected|ideal)_","",name)
        if other==name or other not in funcs:
            continue
        for enum in enums[:12] or [None]:
            for multiplier in [1,2,0]:
                settings={"t":LogTime(multiplier),"time":LogTime(multiplier),
                          "T2":1,"shots":1,"bell_state":enum,"state":enum}
                try:
                    args=[settings[key] for key in params]
                    def run(method,word):
                        sim=Machine(funcs,word)
                        sim.invoke(init,[sim.obj,*args])
                        return sim.invoke(funcs[method],[sim.obj]),sim.events
                    prediction,events=run(name,None)
                    need(not events and type(prediction) in (int,F))
                    # Try the zero outcome for each classical register width.
                    for width in range(1,5):
                        try:
                            _,record=run(other,"0"*width)
                        except UNSUPPORTED:
                            continue
                        break
                    else:
                        continue
                    event,=record
                    need(event["shots"]==1 and not event.get("compiled"))
                    scores={}
                    for word in event["law"]:
                        score,trace=run(other,word)
                        need(trace==record and type(score) in (int,F))
                        scores[word]=score
                    mean=sum(scores[w]*p for w,p in event["law"].items())
                    yield dict(pair=[name,other],enum=enum,time_in_log2=multiplier,
                               theory=prediction,statistic=scores,mean=mean,trace=event,
                               difference=mean-prediction)
                except UNSUPPORTED:
                    continue


def sweeps(tree):
    """Recover a fresh-circuit experiment, selected marginal and fit data edges."""
    env={}
    funcs=functions(tree)
    for s in tree.body:
        if isinstance(s,ast.For) and isinstance(s.target,ast.Name):
            axis=s.target.id
            if any(isinstance(v,ast.Name) and v.id==axis and isinstance(v.ctx,ast.Load)
                   for t in s.body for v in ast.walk(t)):
                continue
            try:
                from copy import deepcopy
                end=s.body[-1].value
                need(isinstance(end,ast.Call) and isinstance(end.func,ast.Attribute)
                     and end.func.attr=="append" and len(end.args)==1)
                series=ast.unparse(end.func.value)
                fits=[f.lineno for f in ast.walk(tree) if isinstance(f,ast.Call)
                      and ast.unparse(f.func).split(".")[-1]=="curve_fit" and len(f.args)>=3
                      and f.lineno>s.end_lineno and ast.unparse(f.args[1])==ast.unparse(s.iter)
                      and ast.unparse(f.args[2])==series]
                need(fits and any(isinstance(t,ast.Call) and ast.unparse(t.func)=="QuantumCircuit"
                                  for t in ast.walk(s)))
                def observe(word):
                    m=Machine(funcs,word)
                    local=deepcopy(env)
                    m.block(s.body[:-1],local)
                    result=m.expr(end.args[0],local)
                    row,=m.events
                    return result,row
                for width in range(1,5):
                    try:
                        _,row=observe("0"*width)
                    except UNSUPPORTED:
                        continue
                    break
                else:
                    continue
                scores={}
                for word in row["law"]:
                    v,rec=observe(word)
                    need(row==rec and type(v) in (int,F))
                    scores[word]=v
                yield dict(line=s.lineno,axis=axis,series=series,fits=fits,trace=row,
                           point_scores=scores,point_mean=sum(row["law"][w]*v for w,v in scores.items()))
            except UNSUPPORTED:
                continue
        else:
            try:
                Machine(funcs).block([s],env)
            except UNSUPPORTED:
                if isinstance(s,ast.Assign):
                    for k in s.targets:
                        if isinstance(k,ast.Name):
                            env.pop(k.id,None)


def collapsed(tree):
    """Surface exact Bell ambiguity for score functions admitting a counts argument."""
    for fn in ast.walk(tree):
        if not isinstance(fn,ast.FunctionDef) or "fidel" not in fn.name.lower():
            continue
        names=[a.arg for a in fn.args.args]
        if "counts" not in names:
            continue
        try:
            stats=[]
            for w in ["00","01","10","11"]:
                values={"counts":{w:1024},"shots":1024,"n":2,"num_qubits":2}
                score=Machine({}).invoke(fn,[values[k] for k in names])
                need(type(score) in (int,F))
                stats.append(score)
            yield dict(function=fn.name,line=fn.lineno,point_scores=stats,
                       question="If targeting Bell phase fidelity, Z counts alone cannot separate opposite phases")
        except UNSUPPORTED:
            continue


def scan(row):
    result=dict(id=row["id"],pairs=[],sweeps=[],questions=[])
    try:
        tree=ast.parse(row["source"])
    except (SyntaxError,RecursionError):
        return result
    for node in tree.body:
        if isinstance(node,ast.ClassDef):
            result["pairs"].extend(paired(node))
    result["sweeps"]=list(sweeps(tree))
    result["questions"]=[q for q in inspect(row)["questions"] if q["kind"]=="registration"]+list(collapsed(tree))+list(traces(tree))
    return result


if __name__=="__main__":
    print(json.dumps([scan(r) for r in json.loads(Path(sys.argv[1]).read_text())],default=str,indent=2))
