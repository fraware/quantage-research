"""Exact real amplitudes up to a common scale. Site zero is the low bit."""
from fractions import Fraction
from itertools import product


def states(n, gates):
    if type(n) is not int or not 1 <= n <= 8 or len(gates)>128:
        raise ValueError('unsupported dimensions')
    v = [1]+[0]*((1<<n)-1)
    yield v
    for op, wires, angle, _ in gates:
        if angle is not None or len(set(wires))!=len(wires) or any(
                type(q) is not int or not 0<=q<n for q in wires):
            raise ValueError('unsupported operands')
        if len(wires)!={'h':1,'x':1,'z':1,'id':1,'cx':2,'cz':2,'swap':2,'ccx':3}.get(op):
            raise ValueError('unsupported operation')
        a = 1<<wires[-1]
        controls = sum(1<<j for j in wires[:-1])
        out = []
        for i,x in enumerate(v):
            enabled = i & controls == controls
            if op=='h':
                y = (-x if i&a else x)+v[i^a]
            elif op in ('cx','x','ccx'):
                y = v[i^a] if enabled else x
            elif op=='swap':
                y = v[i^a^controls] if bool(i&a)!=enabled else x
            elif op=='id':
                y = x
            else:
                y = -x if enabled and i&a else x
            out.append(y)
        v = out
        yield v


def norm(v):
    return sum(x*x for x in v)


def overlap(v,w):
    return Fraction(sum(a*b for a,b in zip(v,w,strict=True))**2,norm(v)*norm(w))


def split(v,mask):
    """Rank one iff all entries factor around one nonzero pivot."""
    pivot = next(i for i,a in enumerate(v) if a)
    return all(a*v[pivot]==v[(i&mask)|(pivot&~mask)]*v[(pivot&mask)|(i&~mask)]
               for i,a in enumerate(v))


def kind(v):
    n = len(v).bit_length()-1
    if all(split(v,1<<i) for i in range(n)):
        return 'product'
    if any(split(v,m) for m in range(1,1<<(n-1))):
        return 'biseparable'
    return 'all cuts entangled'


def law(v, mapping, width):
    out = {}
    for i,x in enumerate(v):
        if x:
            word = sum(((i>>q)&1)<<c for c,q in mapping)
            key = format(word, f'0{width}b')
            out[key] = out.get(key,0)+x*x
    return {k:str(Fraction(x,norm(v))) for k,x in sorted(out.items())}


def product_probe(v):
    """A probability-one outcome in a complete product basis fixes the state."""
    result = []
    for q in range(len(v).bit_length()-1):
        a = 1<<q
        for op,sign in product('ZX',(1,-1)):
            if all((v[i^a] if op=='X' else (-x if i&a else x))==sign*x for i,x in enumerate(v)):
                result.append([op,sign])
                break
        else:
            return None
    return result


def event(v,probe):
    """Exact probability of the specified single product-basis event."""
    amplitudes = [1]
    for axis,sign in probe:
        pair = [1,sign] if axis=='X' else [int(sign==1),int(sign==-1)]
        amplitudes = [x*y for x in pair for y in amplitudes]
    return overlap(v,amplitudes)
