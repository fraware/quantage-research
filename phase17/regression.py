"""Development controls only. Alias mapping, sign, width transfer and abstention."""
import json
from phase17.scope import analyze,repair


def run():
    source = """def spread(q, n):
    for j in range(1, n):
        q.cx(0, j)
def ghz_state(n):
    q = QuantumCircuit(n,n)
    alias = q
    spread(alias,n)
    alias.measure(range(n),reversed(range(n)))
    return q
"""
    before = analyze(source)
    proposal = repair(source,before)
    if len(before)!=7 or not all(r['conflict'] for r in before) or not proposal:
        raise ValueError('missing domain repair')
    for row in proposal['after']:
        n = row['n']
        if row['mapping']!=[(i,n-1-i) for i in range(n)] or row['law']!={'0'*n:.5,'1'*n:.5}:
            raise ValueError('incorrect measurement map')
    signed = """# GHZ state
c = QuantumCircuit(3,3)
c.h(0)
c.cx(0,1)
c.cx(1,2)
c.z(2)
c.measure(range(3),range(3))
"""
    negative, = analyze(signed)
    positive, = analyze(signed.replace('c.z(2)',''))
    if negative['law']!=positive['law'] or not negative['conflict'] or positive['conflict']:
        raise ValueError('phase confusion')
    if analyze(signed.replace('c.z(2)','mystery(c)')):
        raise ValueError('unresolved call')
    transform = """q = QuantumCircuit(3,3)
q.x(0)
r = q.reverse_bits()
r.measure([2,0,1],[1,2,0])
"""
    row, = analyze(transform)
    if row['law']!={'010':1.}:
        raise ValueError('bit reversal')
    return dict(widths=len(before), common_law=negative['law'], transformed=row['law'],
                repair=proposal['replacement'], unsupported='abstain')


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
