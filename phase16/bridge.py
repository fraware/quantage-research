"""Re-derive conditional design budgets from Phase XVI uncertainty bounds."""
import json
from fractions import Fraction as F
from pathlib import Path
from phase15.design import minimum
from phase16.certificate import area, samples


def allocate(p,q,a,b,d):
    low=(1-p)*b+p*d
    high=(q-p)*a-p*d
    gap=high-low
    if gap<=0 or p>=1 or q<=0:
        return None
    h=max(F(1,2),a-d)
    v=h*(1-h)
    left,right=2,4
    while minimum(right,p,v,gap)[0]>gap**2:
        right*=2
    while left<right:
        k=(left+right)//2
        if minimum(k,p,v,gap)[0]<=gap**2:
            right=k
        else:
            left=k+1
    cost,n=minimum(left,p,v,gap)
    if not cost<=gap**2<minimum(left-1,p,v,gap)[0]:
        raise ArithmeticError('allocation')
    return dict(science=n,calibration=left-n,total=left,threshold=(low+high)/2)


def budgets():
    cert=json.loads(Path(__file__).with_name('certificate.json').read_text())
    scale=cert['scale']
    fidelity=F(cert['reference'][0],scale)
    error=F(cert['bias_upper'],scale)
    drive=area(samples(True,0),True)
    read=area(samples(False,0),False)
    rows=[]
    for gain in [F(0),F(1,10000),F(1,2000),F(1,1000),F(1,100)]:
        overlap=max(F(0),fidelity-4*gain*drive)
        bias=error+gain*(error+4*read)
        p=min(F(1),F(1,2)+bias)
        q=max(F(0),overlap-bias)
        for drift in (F(0),F(1,100)):
            rows.append(dict(gain=gain,drift=drift,overlap=overlap,P=p,Q=q,
                             plan=allocate(p,q,F(4,5),F(1,10),drift)))
    return dict(prep_area=drive,read_area=read,rows=rows)


if __name__=='__main__':
    print(json.dumps(budgets(),indent=2,default=str))
