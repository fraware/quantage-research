"""Sharp scalar separation and integer allocation under a Bernstein certificate."""
from fractions import Fraction as F
import json
from phase15.physical import P,Q,design,frequency,require


def margin(a,b,d):
    """Exhibit a pair attaining the contrast lower bound on sup distance."""
    gap=(Q-P)*a-(1-P)*b-2*P*d
    t=gap/(1+P)
    require(gap>0 and 0<=b<=a<=a+2*d+t<=1 and d>=0,'outside margin theorem')
    c=a+2*d+t
    null=[P*c+(1-P)*b,c-d]
    alt=[Q*a,a+d]
    require(null[1]-alt[1]==alt[0]-null[0]==t,'touching points')
    return dict(distance=t,null=null,alternative=alt)


def minimum(total,p,v,gap):
    """Convex integer minimization at fixed total. Return scaled denominator and N."""
    require(total>=2 and gap>0 and p>0 and v>=0,'invalid minimization')
    def cost(n):
        inv=F(1,n)
        ref=p/(total-n)
        return 6*inv+24*v*p*ref+4*gap*max(inv,ref)
    left,right=1,total-1
    while left<right:
        k=(left+right)//2
        if cost(k)<=cost(k+1):
            right=k
        else:
            left=k+1
    return cost(left),left


def plan(a,b,d):
    original=design(a,b,d)
    require('threshold' in original,'overlap')
    gap=original['gap']
    floor=max(F(1,2),a-d)
    v=floor*(1-floor)
    lo,hi=2,original['total']
    while minimum(hi,P,v,gap)[0]>gap**2:
        hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if minimum(mid,P,v,gap)[0]<=gap**2:
            hi=mid
        else:
            lo=mid+1
    cost,n=minimum(lo,P,v,gap)
    require(cost<=gap**2<minimum(lo-1,P,v,gap)[0],'budget')
    return dict(floor=a,leakage=b,drift=d,science=n,reference=lo-n,total=lo,
                threshold=original['threshold'],hoeffding=original['total'],
                margin=margin(a,b,d))


def decide(science,reference,a,b,d):
    fixed=plan(a,b,d)
    s,n=frequency(science)
    r,m=frequency(reference)
    require(n==fixed['science'] and m==fixed['reference'],'incorrect allocation')
    return 'alternative' if s-P*r>=fixed['threshold'] else 'null'


def replay():
    for total in range(2,200):
        for v in [F(1,4),F(1,50)]:
            gap=F(1,20)
            f,n=minimum(total,P,v,gap)
            direct=min((24*(F(1,4*i)+P**2*v/(total-i))+4*gap*max(F(1,i),P/(total-i)),i)
                       for i in range(1,total))
            require((f,n)==direct,'integer allocation')
    return [plan(a,b,d) for a,b in [(F(4,5),F(1,10)),(F(23,25),F(1,20))]
            for d in (F(0),F(1,200),F(1,100))]


if __name__=='__main__':
    print(json.dumps(replay(),default=str,indent=2))
