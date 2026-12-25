"""Cross-check the archived follow-up via displacement bins on the square."""
from base64 import b64decode
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
import json
import numpy as np
from phase6.current import SQUARE
from phase7.ablation import RUN, decompose

PIN = "abc5617bc4189a203ac0c2407efea48619d8429635f2cc72729806f88a1f0c77"


def check():
    raw = b64decode((RUN/"stress.npz.b64").read_bytes())
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("follow-up archive changed")
    report = json.loads((RUN/"stress.json").read_text())
    bits = np.array([list(map(int,format(i,"012b"))) for i in range(4096)])
    with np.load(BytesIO(raw),allow_pickle=False) as data:
        for key,label in (("probabilities","population"),("counts","single_sample")):
            for row,ref in zip(data[key],report[label],strict=True):
                values = decompose(row,ref[:3])
                reduced = [float(values[k]) for k in
                           ("without_variance","without_extra","without_both")]
                np.testing.assert_allclose(reduced,ref[3:],atol=1e-12,rtol=0)
                cov = np.cov(bits.T,aweights=row,ddof=0)
                bins = defaultdict(list)
                for i,(x,y) in enumerate(SQUARE):
                    for j,(u,v) in enumerate(SQUARE):
                        if i != j:
                            bins[x-u,y-v].append(4*(-1)**(x-u+y-v)*cov[i,j])
                by_bin = sum(map(np.mean,bins.values()))
                by_pair = sum(map(sum,bins.values()))/12
                np.testing.assert_allclose([by_bin,by_pair],[ref[0],ref[5]],
                                           atol=1e-12,rtol=0)
            a,b = report[label]
            if not (a[0]>b[0] and a[5]<b[5]):
                raise ValueError("weighting reversal missing")
    np.testing.assert_allclose(report["notebook_loss"],
                               [1-row[2]/13 for row in report["single_sample"]],
                               atol=1e-10,rtol=0)


if __name__ == "__main__":
    check()
