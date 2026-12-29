"""Deterministic data-only replay. Errors retained by position."""
import json
from pathlib import Path
import sys
from phase17.scope import scan
from phase16.study import proposed


def replay(row):
    out = {}
    for key,method in [('current',scan),('previous',proposed)]:
        try:
            out[key] = method(row)
        except Exception as exc:
            out[key] = dict(id=row['id'],error=type(exc).__name__)
    return out


if __name__=='__main__':
    print(json.dumps([replay(r) for r in json.loads(Path(sys.argv[1]).read_text())],indent=2))
