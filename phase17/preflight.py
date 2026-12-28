"""Adapter regression tests only. No human or external evaluation records."""
import json
from phase17.pilot import decide


def run():
    base = """q = QuantumCircuit(2,2)
# Expected measurements: 00 and 11, each 50%
q.h(0)
q.cx(0,1)
q.measure([0,1],[0,1])
"""
    def packet(source):
        return json.dumps(dict(source=source,domain='ideal',context='development',
                               environment='static')).encode()
    fault = base.replace('q.cx(0,1)','q.z(0)')
    example = decide(packet(fault))
    if example['decision']!='contradiction' or example['witness']!='01':
        raise ValueError('missing discrepancy')
    for s in (base,fault.replace('Expected','Possible'),fault+'other(q)\n',
              fault.replace('q.h(0)','q.h(0)\nunknown(q)')):
        if decide(packet(s))['decision']!='abstain':
            raise ValueError('unsupported verdict')
    return dict(development_cases=5, external_cases=0)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
