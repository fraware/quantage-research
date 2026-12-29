"""Non-EOM 5 MHz design. Numeric replay and optional Pulser 1.9.0 comparison."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

from phase12.continuous import POINTS, V, BITS, WEIGHT, ADJ
from phase16.search import N, READ_START, GUARD, CUT


def check(ok,what):
    if not ok:
        raise ArithmeticError(what)


def commands():
    def read(name):
        return np.array(json.loads(Path(__file__).with_name(name).read_text())['commands'])
    prep,readout=read('prep.json'),read('read.json')
    check(prep.shape==(60,2) and readout.shape==(48,2),'dimensions')
    for u in (prep,readout):
        check(np.all((u[:,0]>=np.pi/10)&(u[:,0]<=4*np.pi)),'amplitude')
        check(np.all(abs(u[:,1])<=20*np.pi),'detuning')
    check(prep[0,1]==0,'zero initial detuning')
    check(READ_START+len(readout)*80+GUARD==N==6000,'duration')
    check(all(x%4==0 and x>=16 for x in [20,80,READ_START-20*len(prep),GUARD]),'clock')
    return prep,readout


def waveform(kind,k=0):
    """1 ns sampling. Reference omits readout. Read-only omits preparation."""
    prep,readout=commands()
    raw=np.zeros((N,2))
    if kind!='read':
        raw[:1200]=np.repeat(prep,20,axis=0)
    if kind!='reference':
        raw[READ_START:N-GUARD]=np.repeat(readout,80,axis=0)
    out=np.empty_like(raw,dtype=complex)
    for i,x in enumerate(raw.T):
        pad=136*(1+i)
        y=np.pad(x,pad)
        fc=.005/np.sqrt(2*np.log(2))
        response=np.exp(-(np.fft.fftfreq(len(y))/fc)**2)
        out[:,i]=np.fft.ifft(np.fft.fft(y)*response).real[pad-136:pad-136+N]
    out[READ_START:,0]*=np.exp(2j*np.pi*k/9)
    return out


def propagate(job):
    kind,k,tol=job
    u=waveform(kind,k)
    wave=CubicSpline(np.arange(N+1),np.vstack([u,[0,0]]))
    signs=2*BITS-1
    def rhs(t,state):
        a,d=wave(t)
        neighbors=state[ADJ]
        drive=a.real*neighbors.sum(axis=1)+1j*a.imag*(signs*neighbors).sum(axis=1)
        return -.001j*((V-d.real*WEIGHT)*state+.5*drive)
    psi=np.zeros(256,complex)
    psi[0]=1
    start,stop={'read':(N,CUT),'reference':(0,CUT),'both':(0,N)}[kind]
    sol=solve_ivp(rhs,(start,stop),psi,t_eval=[stop],method="DOP853",
                  atol=tol/100,rtol=tol,max_step=3)
    check(sol.success and abs(np.linalg.norm(sol.y[:,-1])-1)<1e-8,'solver')
    return sol.y[:,-1]


def numeric(workers):
    prep,readout=commands()
    actual=np.vstack([prep,readout])
    report=dict(min_amp=float(actual[:,0].min()),max_amp=float(actual[:,0].max()),
                max_abs_det=float(abs(actual[:,1]).max()),duration=N,
                terminal=abs(waveform('both')[-1]).tolist())
    with ProcessPoolExecutor(workers) as pool:
        for tol in (1e-10,1e-12):
            jobs=[('reference',0,tol)]+[(s,k,tol) for s in ('both','read') for k in range(9)]
            raw=np.stack(list(pool.map(propagate,jobs)))
            if tol==1e-10:
                previous=raw
            else:
                report['max_amplitude_difference']=float(abs(previous-raw).max())
                check(report['max_amplitude_difference']<1e-7,'refinement')
    psi=raw[0]
    target=np.zeros(256)
    target[[85,170]]=1/np.sqrt(2)
    truth=float(abs(target@psi)**2)
    values=abs(raw[1:10,0])**2
    probes=raw[10:].T
    effect=probes@probes.conj().T/9
    ideal=np.outer(target,target)
    spectral=float(abs(np.linalg.eigvalsh(effect-ideal)).max())
    separated=float(np.vdot(psi,effect@psi).real)
    bias=float(values.mean()-truth)
    check(truth>.85 and abs(bias)<.025 and spectral<.05,'nominal target')
    report.update(reference=truth,phases=values.tolist(),mean=float(values.mean()),
                  bias=bias,separated=separated,read_operator_error=spectral,
                  reference_read_difference=float(values.mean()-separated))
    return report


def native():
    """Construct and sample nine programs on an offline non-EOM proxy."""
    from pulser import Pulse, Sequence
    from pulser.channels import Rydberg
    from pulser.devices import AnalogDevice
    from pulser.register import RegisterLayout
    from pulser.sampler import sample
    channel=Rydberg.Global(max_abs_detuning=20*np.pi,max_amp=4*np.pi,
                           clock_period=4,min_duration=16,max_duration=N,
                           min_avg_amp=np.pi/10,mod_bandwidth=5,custom_phase_jump_time=0)
    check(channel.rise_time==136 and channel.phase_jump_time==0,'filter timing')
    proxy=replace(AnalogDevice,name='Offline5MHz',channel_objects=(channel,),
                  max_atom_num=100,max_radial_distance=46,max_runs=1000,
                  min_layout_traps=60,max_layout_traps=217,min_layout_filling=.35,
                  max_layout_filling=.55,pre_calibrated_layouts=())
    grid=[(5*i-17.5,5*j-17.5) for i in range(8) for j in range(8)
          if i not in (0,7) or j not in (0,7)]
    layout=RegisterLayout(grid)
    register=layout.define_register(*layout.get_traps_from_coordinates(*(POINTS-2.5)))
    proxy.validate_layout(layout)
    proxy.validate_register(register)
    proxy.validate_layout_filling(register)
    prep,readout=commands()
    errors=[]
    for k in range(9):
        seq=Sequence(register,proxy)
        seq.declare_channel('drive','rydberg_global')
        for a,d in prep:
            seq.add(Pulse.ConstantPulse(20,float(a),float(d),0.),'drive')
        seq.delay(600,'drive')
        for a,d in readout:
            seq.add(Pulse.ConstantPulse(80,float(a),float(d),float(2*np.pi*k/9)),'drive')
        seq.delay(GUARD,'drive')
        seq.measure('ground-rydberg')
        check(seq.get_duration(include_fall_time=True)==N,'duration with fall time')
        raw=sample(seq,modulation=True,extended_duration=N).channel_samples['drive']
        actual=np.column_stack([raw.amp.as_array()*np.exp(1j*raw.phase.as_array()),
                                raw.det.as_array()])
        errors.append(float(abs(actual-waveform('both',k)).max()))
    check(max(errors)<1e-8,'Pulser sample comparison')
    return dict(duration_ns=N,max_errors=errors)


def verify(report):
    saved=json.loads(Path(__file__).with_name('controls.json').read_text())
    for name in ('reference','mean','phases','bias','read_operator_error','separated'):
        np.testing.assert_allclose(report[name],saved[name],atol=1e-7,rtol=0)
    cert=json.loads(Path(__file__).with_name('certificate.json').read_text())
    lo,hi=np.array(cert['reference'])/cert['scale']
    check(lo-1e-9<report['reference']<hi+1e-9,'reference discrepancy')
    check(abs(report['bias'])<cert['bias_upper']/cert['scale'],'read discrepancy')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--native',action='store_true')
    args=parser.parse_args()
    report=numeric(args.workers)
    verify(report)
    if args.native:
        report['pulser']=native()
    print(json.dumps(report,indent=2,allow_nan=False))
