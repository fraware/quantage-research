"""Recompute the nominal continuous reference and all nine physical phases."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import numpy as np
from phase12 import continuous

HERE = Path(__file__).parent


def propagate(arg):
    commands, index = arg
    phase = None if index < 0 else index*(2*np.pi/9)
    original = continuous.HIST
    try:
        continuous.HIST = np.repeat(commands,20,axis=0)
        return continuous.evolve(208,phase,False,1e-12)
    finally:
        continuous.HIST = original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--search-dir',type=Path,help='directory of opt0.json through opt17.json')
    parser.add_argument('--workers',type=int,choices=(1,2,3),default=1)
    args = parser.parse_args()
    if args.search_dir:
        runs = [json.loads((args.search_dir/f"opt{i}.json").read_text()) for i in range(18)]
        record = max(runs,key=lambda row:row['trace'][-1]['best']).copy()
        record["all_runs"] = [dict(seed=x['seed'],trace=x['trace']) for x in runs]
    else:
        record = json.loads((HERE/'prep.json').read_text())
    commands = record['commands']
    jobs = [(commands,i) for i in range(-1,9)]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        truth,*observed = pool.map(propagate,jobs)
    if not args.search_dir:
        np.testing.assert_allclose([truth,*observed],[record['truth'],*record['probabilities']],
                                   rtol=0,atol=1e-7)
    record.update(truth=truth,probabilities=observed,bias=float(np.mean(observed)-truth))
    print(json.dumps(record,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
