"""Forward checkerboard fidelity enclosures, reusing Phase XI exact arithmetic."""
import argparse
from fractions import Fraction as F
import json
from multiprocessing import Pool
from pathlib import Path

from phase10.robust import SCALE, NODES, GAIN_STEP, sqrt_upper
from phase11.filter_kernel import _prefix, _second, Q, S
from phase11.filter_certificate import propagate, length, interpolate
from phase12.memory import certificate

CUT = 1148
TOTAL = 6000
ERROR = F(CUT,1000)*(4*F(101,100)+8)*F(8,Q)
REPORT = 10**12


def floor(x):
    return int(x*REPORT//1)


def ceil(x):
    return -floor(-x)


def controls(commands):
    """Fixed-length zero-suffix reference, in chronological order."""
    if (len(commands)!=47 or commands[0][1] or
            not all(0<a<=F(1255,100) and abs(d)<=48 for a,d in commands)):
        raise ValueError("outside command envelope")
    channels=[]
    for i in range(2):
        m=TOTAL + 170*(i+1)
        prefix=_prefix(m)
        blocks=[]
        for j,cmd in enumerate(commands):
            value=cmd[i]*10**6
            if value.denominator!=1:
                raise ValueError("command precision")
            blocks.append((m-85-20*j+1,value.numerator))
        values=[sum(v*(prefix[t+b]-prefix[t+b-20]) for b,v in blocks)
                *(Q//10**6)//S for t in range(TOTAL)] + [0]
        s=_second(values)
        # Phase XI checks only its shorter range internally.
        if (s[1]!=values[0]-2*values[1]+values[2] or
            s[-2]!=values[-3]-2*values[-2]+values[-1] or
            s[0]!=2*s[1]-s[2] or s[-1]!=2*s[-2]-s[-3]):
            raise ArithmeticError("spline endpoints")
        for t in range(2,TOTAL-1):
            residual=s[t-1]+4*s[t]+s[t+1]-6*(values[t-1]-2*values[t]+values[t+1])
            if abs(residual)>6:
                raise ArithmeticError("spline residual")
        channels.append([(6*values[t],6*(values[t+1]-values[t])-2*s[t]-s[t+1],
                          3*s[t],s[t+1]-s[t]) for t in range(CUT)])
    return list(zip(*channels,strict=True))


def certify(workers):
    data=json.loads(Path(__file__).with_name("prep.json").read_text(),parse_float=F)
    if NODES!=9 or GAIN_STEP!=F(1,400):
        raise ValueError("gain grid changed")
    path=controls(data["commands"])
    area=length(path)
    with Pool(workers) as pool:
        rows=pool.starmap(propagate,[(i,path) for i in range(NODES)])
    values=[F((r[85]+r[170])**2+(s[85]+s[170])**2,2*SCALE**2) for r,s,_ in rows]
    err=[e for _,_,e in rows]
    nominal=values[4]-err[4]*(2+err[4])-ERROR
    upper=2*values[4]-nominal
    if not nominal <= data["truth"] <= upper:
        raise ArithmeticError("forward solver mismatch")
    lower=[]
    for j in range(8):
        _,prop,rem,basis=interpolate([[F(0)]*9]*9,err,j,area)
        lower.append(min(sum(a*b for a,b in zip(row,values,strict=True)) for row in basis)
                     -prop-rem-ERROR)
    # Duhamel gives a chord bound, then use a unit-vector cap.
    chord=F(4,100)*(area+F(CUT,1000)*F(8,Q))
    alignment=1-chord**2/2
    if not (0<alignment<1 and 0<nominal<1):
        raise ArithmeticError("outside spherical cap")
    amp=(sqrt_upper(nominal)-F(1,SCALE))*alignment - sqrt_upper((1-nominal)*(1-alignment**2))
    any_gain=max(F(0),amp)**2
    memory=certificate()
    read=F(memory["gaps_ns"][208]["ramp_upper"],memory["scale"])
    if min(lower)<F(9,10) or any_gain<=F(1,2):
        raise ArithmeticError("preparation goal")
    return dict(scale=REPORT,nominal=[floor(nominal),ceil(upper)],
                residual_upper=ceil(max(err)),sample_propagation_upper=ceil(ERROR),
                static_by_cell_lower=list(map(floor,lower)),
                static_lower=floor(min(lower)),area_upper=ceil(area+F(CUT,1000)*F(8,Q)),
                chord_upper=ceil(chord),arbitrary_gain_lower=floor(any_gain),
                recorded_static_prep_ramp_read_lower=floor(min(lower)-read),
                recorded_arbitrary_prep_ramp_read_lower=floor(any_gain-read))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2,3),default=1)
    print(json.dumps(certify(parser.parse_args().workers),indent=2))
