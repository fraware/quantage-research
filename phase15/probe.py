"""One-occurrence phase response and bounded intervention search."""
import math
import numpy as np


def evolve(v,gate):
    op,sites,t,_=gate
    i=np.arange(len(v))
    a=1<<sites[0]
    b=1<<sites[-1]
    bit=(i&a)!=0
    z=1-2*bit
    if op=='h':
        return (z*v+v[i^a])/math.sqrt(2)
    if op=='x':
        return v[i^a]
    if op=='y':
        return -1j*z*v[i^a]
    if op=='id':
        return v
    if op in ('cx','ccx'):
        mask=sum(1<<j for j in sites[:-1])
        return v[i^np.where((i&mask)==mask,b,0)]
    if op=='swap':
        return v[i^np.where(bit!=((i&b)!=0),a|b,0)]
    if op in ('qft','iqft'):
        m=v.reshape(-1,1<<len(sites))
        return (np.fft.ifft if op=='qft' else np.fft.fft)(m,norm='ortho').ravel()
    if op in ('rx','ry'):
        return math.cos(t/2)*v-1j*math.sin(t/2)*evolve(v,(op[1],sites,None,0))
    if op=='rz':
        return v*np.exp(-.5j*t*z)
    if op=='rzz':
        return v*np.exp(-.5j*t*z*(1-2*((i&b)!=0)))
    if op in ('cp','cu1','cz'):
        bit=bit&((i&b)!=0)
    if t is None:
        t=math.pi*{'z':1,'cz':1,'s':.5,'sdg':-.5,'t':.25,'tdg':-.25}[op]
    return v*np.exp(1j*t*bit)


def distribution(trace,gates):
    v=np.zeros(1<<trace['n'],complex)
    v[0]=1
    for gate in gates:
        v=evolve(v,gate)
    labels=sum(((np.arange(len(v))>>q)&1)<<i for i,q in enumerate(trace['read']))
    law=np.bincount(labels,weights=abs(v)**2,minlength=1<<len(trace['read']))
    if abs(sum(law)-1)>1e-10:
        raise ArithmeticError('normalization')
    return law


def probabilities(law):
    width=int(math.log2(len(law)))
    return {format(j,f'0{width}b'):round(float(p),12) for j,p in enumerate(law) if p>1e-12}


def contrast(trace,j,before=(),after=()):
    gates=[*before,*trace['gates'],*after]
    idx=len(before)+j
    op,q,t,line=gates[idx]
    laws=[]
    for a in (0,math.pi/2,math.pi):
        gates[idx]=(op,q,a,line)
        laws.append(distribution(trace,gates))
    center=(laws[0]+laws[2])/2
    c,s=laws[0]-center,laws[1]-center
    radius=np.hypot(c,s)
    w=int(np.argmax(radius))
    theta=math.atan2(s[w],c[w])
    # Maximal swing for one recorded word, not full-law TV.
    return dict(word=format(w,f"0{len(trace['read'])}b"),swing=round(float(2*radius[w]),12),
                angle=round(theta,12),center=round(float(center[w]),12))


def options(trace):
    for i in range(trace['n']):
        for op in ('x','h'):
            yield [[op,[i],None,0]],[]
    for i in trace['read']:
        for op in (['h'],['sdg','h']):
            yield [],[[x,[i],None,0] for x in op]


def analyze(trace):
    gates=trace['gates']
    base=distribution(trace,gates)
    probes=[]
    for j in [i for i,g in enumerate(gates) if g[2] is not None][:16]:
        test=contrast(trace,j)
        row=dict(index=j,source=test)
        if test['swing']<=1e-9:
            candidates=[]
            for before,after in options(trace):
                candidate=contrast(trace,j,before,after)
                if candidate['swing']>1e-8:
                    candidates.append(dict(before=before,after=after,result=candidate))
            if candidates:
                row['intervention']=max(candidates,key=lambda x:x['result']['swing'])
        probes.append(row)
    return dict(trace=trace,law=probabilities(base),probes=probes)
