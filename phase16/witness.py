"""Conservative two-setting certificate, for calibrated ideal measurement only."""
from fractions import Fraction as F
import json
from itertools import product
from phase15.physical import require,sqrt_upper


def interval(extreme,parity):
    """Sharp population interval for max fidelity with GHZ plus or minus."""
    p,r=F(extreme),abs(F(parity))
    require(0<=p<=1 and r<=1,'invalid populations')
    return (p+max(0,r+p-1))/2,(p+min(p,r+1-p))/2


def stats(z_counts,x_counts):
    """Independent shots, same fixed state, calibrated projective measurements."""
    for hist in (z_counts,x_counts):
        require(isinstance(hist,dict) and hist,'empty counts')
        require(all(type(k)==str and len(k)>=2 and set(k)<={'0','1'} and
                    type(v)==int and v>=0 for k,v in hist.items()),'invalid word or count')
    widths={len(k) for hist in (z_counts,x_counts) for k in hist}
    require(len(widths)==1,'mixed register widths')
    n=widths.pop()
    nz,nx=sum(z_counts.values()),sum(x_counts.values())
    require(nz and nx,'zero shots')
    p=F(z_counts.get('0'*n,0)+z_counts.get('1'*n,0),nz)
    r=F(sum((-1)**s.count('1')*v for s,v in x_counts.items()),nx)
    # For each sign, combine the two independent sample means before
    # applying Hoeffding. Two sign choices cost at most 2 exp(-4).
    penalty=sqrt_upper(2*(F(1,nz)+F(1,nx)))
    lower=max(F(0),p+(abs(r)-1)/2-penalty)
    return dict(extreme=p,parity=r,sign='+' if r>=0 else '-',lower=lower,
                certified=lower>F(1,2),z_shots=nz,x_shots=nx)


def test():
    # Tightness by allocating signed coherence to the two parity blocks.
    checked=0
    for i,j in product(range(41),repeat=2):
        p,r=F(i,40),F(j,40)
        for f in interval(p,r):
            c=2*f-p
            require(0<=c<=p and abs(r-c)<=1-p,'unattainable endpoint')
            checked+=1
    examples={}
    for n in (2,3,5,8,12):
        shots=4096
        zero='0'*n
        cat={zero:shots//2,'1'*n:shots//2}
        x={format(j,f'0{n}b'):shots//(2**(n-1)) for j in range(2**n) if j.bit_count()%2==0}
        plus={format(j,f'0{n}b'):shots//(2**n) for j in range(2**n)}
        # Product across a bipartition. Extreme mass .5, parity +1.
        split={k:shots//4 for k in [zero,'1'*n,'0'+'1'*(n-1),'1'+'0'*(n-1)]}
        both={format(j,f'0{n}b'):shots//(2**(n-2)) for j in range(2**(n-1)) if j.bit_count()%2==0}
        for name,z,basis,want in [('cat',cat,x,True),('plus',plus,{zero:shots},False),
                                  ('split',split,both,False)]:
            row=stats(z,basis)
            require(row['certified']==want,'control')
            row['original_population_score']=(row['extreme']+abs(row['parity']))/2
            examples[f'{name}-{n}']=row
    return dict(fixtures='exact population histograms, no QPU',endpoints=checked,examples=examples)


if __name__=='__main__':
    print(json.dumps(test(),indent=2,default=str))
