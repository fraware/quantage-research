"""Reconcile numeric replay against preserved exploratory data and source identities."""
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np

HERE = Path(__file__).resolve().parent


def reconcile(ref, val):
    if isinstance(ref, dict):
        if ref.keys()!=val.keys():
            raise ValueError('key mismatch')
        for k in ref:
            reconcile(ref[k],val[k])
    else:
        if np.shape(ref)!=np.shape(val):
            raise ValueError('shape mismatch')
        np.testing.assert_allclose(ref,val,rtol=0,atol=1e-7,equal_nan=False)


def verify(directory):
    docs = (HERE/'SOURCES.md').read_text()
    corpus = json.loads((HERE/'examples.json').read_text())
    for item, section in zip(corpus, docs.split('## C')[1:], strict=True):
        raw = item['source'].encode()
        git = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        if (not section.startswith(item['id'][1:]+' ') or
            git != re.search(r'Source blob `(\w+)`',section)[1] or
            hashlib.sha256(raw).hexdigest()!=re.search(r'SHA-256 `(\w+)`',section)[1]):
            raise ValueError(item['id'])
    for filename in ['surrogate.json','feedback.json']:
        reconcile(json.loads((HERE/filename).read_text()),json.loads((directory/filename).read_text()))


if __name__=='__main__':
    verify(Path(sys.argv[1]))
