"""Re-run the locked batches across hash seeds. Never execute source text."""
import json
import os
from pathlib import Path
import statistics
import subprocess
import sys
import time

from phase11.reason import reason
from phase11.transfer import analyze, baseline

DIR=Path(__file__).parent


def one():
    result={}
    for batch in ["blind","fresh"]:
        cases=json.loads((DIR/(batch+".json")).read_text())
        stats={}
        for name,method in [("prior",baseline),("first",reason),("second",analyze)]:
            start=time.process_time()
            cases_out=[method(c) for c in cases]
            cost=time.process_time()-start
            answers={}
            for c in cases_out:
                if name=="first":
                    matches=c.get("traces",[])
                elif name=="prior":
                    matches=c["matches"]
                else:
                    matches=c["outputs"]
                answers[c["id"]]=sorted(set((v.get("function",""),v["field"],tuple(
                    v["equal"] if name=="second" else
                    [v["matches"]] if name=="prior" else v["matches"]))
                    for v in matches if v["field"].startswith("return")))
            stats[name]=dict(cpu=cost,returns=answers,raw=cases_out)
        result[batch]=stats
    return result


def aggregate():
    results=[]
    for seed in range(16):
        out=subprocess.check_output([sys.executable,"-m","phase11.audit","single"],
                env={**os.environ,"OPENBLAS_NUM_THREADS":"1","PYTHONHASHSEED":str(seed)})
        results.append(json.loads(out))
    summary={}
    for batch in ("blind","fresh"):
        summary[batch]={}
        for name in ("prior","first","second"):
            records=[r[batch][name] for r in results]
            ref=records[4]["returns"]
            variants=[len({json.dumps(x["raw"][i],sort_keys=True) for x in records})
                      for i in range(len(ref))]
            summary[batch][name]=dict(seeds=list(range(len(results))),
                 cpu_seconds=[v["cpu"] for v in records],
                 median_cpu_seconds=statistics.median(v["cpu"] for v in records),
                 unique_raw_per_case=variants,returns_seed4=ref,
                 changed_return_cases=[k for k in ref if any(x["returns"][k]!=ref[k] for x in records)])
    return summary


if __name__=="__main__":
    print(json.dumps(one() if sys.argv[1:]==["single"] else aggregate(),indent=2))
