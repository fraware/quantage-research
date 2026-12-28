"""Static scientific screens and pre-inspection source repairs for small ideal circuits."""
import json
from pathlib import Path
import sys
import tokenize
import numpy as np
from phase15.contracts import purity, vector, witness
from phase15.extract import UNSUPPORTED
from phase15.probe import probabilities
from phase16.timeline import detailed, targets


def evaluate(tr,spec):
    n=tr['n']
    v=vector(dict(n=n,gates=tr['gates'][:spec['count']]))
    if not abs(np.vdot(v,v)-1)<1e-9:
        raise ArithmeticError
    p=[purity(v,i) for i in range(n)]
    law=probabilities(abs(v)**2)
    result=dict(purities=[round(x,11) for x in p],law=law)
    kind=spec['kind']
    if 'pair' in spec and kind=='entangled':
        axes=[n-1-i for i in spec['pair']]
        matrix=np.moveaxis(v.reshape((2,)*n),axes,[0,1]).reshape(4,-1)
        rho=matrix@matrix.conj().T
        pt=rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        smallest=float(np.linalg.eigvalsh(pt)[0])
        result['partial_transpose_min']=round(smallest,11)
        good=smallest < -1e-8
        if not good and smallest < -1e-10:
            result['decision']='uncertain'
            return result
    elif kind=='superposition':
        good=len(law)>1
    elif kind=='entangled':
        good=min(p)<1-1e-8
        if not good and min(p)<1-1e-10:
            result['decision']='uncertain'
            return result
    elif kind=='bell':
        good=max(p)<.5+1e-9
    elif kind=='ghz':
        good=law=={'0'*n:.5,'1'*n:.5}
    else:
        target=np.zeros_like(v)
        if kind=='ket':
            i,j=[int(s,2) for s in spec['words']]
            target[i]=1
            target[j]={'+':1,'-':-1,'+i':1j,'-i':-1j,'+j':1j,'-j':-1j}[spec['phase']]
        elif kind=='w':
            target[[1<<i for i in range(n)]]=1
        else:
            raise ValueError(kind)
        target/=np.linalg.norm(target)
        f=abs(np.vdot(target,v))**2
        good=f>1-1e-10
        result.update(fidelity=round(float(f),11))
        if not good and n<=5:
            result['witness']=witness(v,target,n)
    result['decision']='compatible' if good else 'conflict'
    return result


def candidates(src,tr,spec):
    """Offer concrete edits, ordered by call count. Each is re-extracted."""
    lines=src.splitlines(keepends=True)
    recv=tr['receiver']
    n=tr['n']
    end=spec['end']
    def indent(i):
        s=lines[i-1]
        return s[:len(s)-len(s.lstrip())]
    def splice(i,j,ops):
        code=''.join(indent(i)+recv+'.'+op+'\n' for op in ops)
        return dict(first=i,last=j,replacement=code),''.join(lines[:i-1])+code+''.join(lines[j:])
    if spec['kind']=='entangled':
        for a,b,start,stop in tr['groups']:
            if not spec['anchor']<=a<=end:
                continue
            if a==b and lines[a-1].lstrip().startswith(recv+'.cx('):
                yield dict(first=a,last=b,replacement=lines[a-1].replace('.cx(','.cz(',1)),''.join(
                    lines[:a-1]+[lines[a-1].replace('.cx(','.cz(',1)]+lines[b:])
            if not spec['inline'] and any(g[0]=='cx' for g in tr['gates'][start:stop]):
                for i in range(n):
                    yield splice(a,a-1,[f'h({i})'])
    if spec['inline']:
        return
    first=tr['groups'][0][0]
    if spec['anchor']==first and spec['kind'] in ('bell','ghz','ket','w'):
        if spec['kind']=='w':
            ops=['x(0)']
            for i in range(n-1):
                theta=2*np.arccos(1/np.sqrt(n-i))
                ops.extend([f'cry({float(theta)!r}, {i}, {i+1})',f'cx({i+1}, {i})'])
        else:
            a,b=[int(x,2) for x in spec.get('words',['0'*n,'1'*n])]
            sites=[i for i in range(n) if (a^b)&(1<<i)]
            root=sites[0]
            ops=[f'h({root})']
            phase=spec.get('phase','+')
            if phase!='+':
                op={'-':'z','+i':'s','-i':'sdg','+j':'s','-j':'sdg'}[phase]
                ops.append(f'{op}({root})')
            ops.extend(f'cx({root}, {i})' for i in sites[1:])
            ops.extend(f'x({i})' for i in range(n) if a&(1<<i))
        # Never delete arbitrary non-gate statements.
        if all(not s.strip() or s.strip().startswith((recv+'.','#','for ')) for s in lines[first-1:end]):
            yield splice(first,end,ops)
    if spec['kind']=='entangled':
        for op in ('cx','cz'):
            for i in range(n):
                for j in range(i+1,n):
                    yield splice(end+1,end,[f'{op}({i}, {j})']) if end<len(lines) and indent(end+1)==indent(tr['start']) else (None,None)


def repair(src,tr,spec):
    for edit,code in candidates(src,tr,spec):
        if not edit:
            continue
        try:
            new=next((x for x in detailed(code) if all(x[k]==tr[k] for k in ('receiver','start','scope','n'))),None)
            if new is None:
                continue
            delta=edit['replacement'].count('\n')-(edit['last']-edit['first']+1)
            end=spec['end']+delta
            group=next((g for g in new['groups'] if g[1]==end),None)
            if not group:
                continue
            fixed=dict(spec,end=end,count=group[3])
            after=evaluate(new,fixed)
            if after['decision']!='compatible':
                continue
            if [x[:3] for x in tr['gates'][spec['count']:]]!=[x[:3] for x in new['gates'][group[3]:]]:
                continue
            return dict(edit=edit,trace=new,checkpoint=fixed,result=after)
        except (SyntaxError,*UNSUPPORTED):
            continue
    return None


def scan(row):
    src=row['source']
    out=dict(id=row['id'],circuits=[])
    try:
        for tr in detailed(src):
            assertions=[]
            for spec in targets(src,tr):
                result=evaluate(tr,spec)
                claim=dict(spec=spec,result=result)
                if result['decision']=='conflict':
                    claim['repair']=repair(src,tr,spec)
                assertions.append(claim)
            out['circuits'].append(dict(trace=tr,assertions=assertions))
    except (SyntaxError,tokenize.TokenError,*UNSUPPORTED) as exc:
        out['abstention']=type(exc).__name__
    return out


if __name__=='__main__':
    print(json.dumps([scan(row) for row in json.loads(Path(sys.argv[1]).read_text())],indent=2))
