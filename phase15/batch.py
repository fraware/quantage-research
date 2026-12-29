"""Preserve an abstention on unparseable source. No source repair or normalization."""
import json
from pathlib import Path
import sys
from phase15.extend import scan as secondary
from phase15.discover import scan as primary
from phase14.discover import scan as previous


def batch(method):
    data=json.loads(Path(__file__).with_name('second.json').read_text())
    for row in data:
        try:
            yield method(row)
        except SyntaxError as exc:
            yield dict(id=row['id'],experiments=[],abstention='syntax',line=exc.lineno)


if __name__=='__main__':
    method={'second':secondary,'comparison':primary,'previous_e':previous}[sys.argv[1]]
    print(json.dumps(list(batch(method)),default=str,indent=2))
