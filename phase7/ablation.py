"""Post-selection diagnostic on the archived first native run, no simulator needed."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

import numpy as np
from phase6.current import exact
from phase6.science import diagonal, _ring_weights

RUN = Path("runs/20261223-phase-vii")
PIN = "7b2c77d1aaac3576748bcce104d29ee639eb75d0b4121c87170bef14af10fb07"


def decompose(row, reference):
    """Treat stored binary64 values as exact rationals, normalizing by their sum."""
    weights = {format(i, "012b"): Fraction(float(x)) for i,x in enumerate(row) if x}
    scale = max(w.denominator for w in weights.values())
    counts = {word:int(w*scale) for word,w in weights.items()}
    signed, positive, ring = exact(counts)
    np.testing.assert_allclose(list(map(float,(signed,positive,ring))), reference,
                               atol=1e-12,rtol=0)

    def term(k):
        return diagonal(_ring_weights(12,[k],4),counts,12,connected=True)

    variance = term(0)
    extra = term(6)
    return dict(signed=signed,positive=positive,ring=ring,variance=variance,
                extra_antipode=extra,without_variance=ring-variance,
                without_extra=ring-extra,without_both=ring-variance-extra)


def replay():
    raw = b64decode((RUN/"native.npz.b64").read_bytes())
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("archive changed")
    baseline = json.loads((RUN/"native.json").read_text())
    output = {}
    with np.load(BytesIO(raw),allow_pickle=False) as data:
        for key,label in (("probabilities","population"),("counts","single_sample")):
            pair = data[key]
            if pair.shape != (2,4096) or not np.isfinite(pair).all() or (pair<0).any():
                raise ValueError(key)
            np.testing.assert_allclose(pair.sum(1),1 if key=="probabilities" else 1000,
                                       atol=1e-12,rtol=0)
            a,b = [decompose(row,ref) for row,ref in zip(pair,baseline[label],strict=True)]
            for name in ("ring","without_extra","without_variance","without_both"):
                if (a[name]-b[name])*(1 if name in ("without_variance","without_both") else -1)<=0:
                    raise ValueError((label,name))
            output[label] = [{k:float(v) for k,v in r.items()} for r in (a,b)]
    return output


if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
