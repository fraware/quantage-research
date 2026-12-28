"""Cross-check the optimized complete sequence with Pulser and QuTiP."""
import json
from pathlib import Path
import numpy as np
from pulser import Pulse, Register, Sequence
from pulser.devices import AnalogDevice
from pulser.sampler import sample
from pulser_simulation import QutipBackendV2
from phase11.filter_design import REVERSE
from phase12.continuous import POINTS, READ, filter_samples


def main():
    data = json.loads(Path(__file__).with_name("prep.json").read_text())
    hist = np.repeat(data["commands"],20,axis=0)
    controls = np.vstack((hist,np.zeros((208,2)),READ))
    if controls.shape != (6000,2):
        raise ValueError("unexpected control count")
    amp = filter_samples(controls[:,0],85)
    det = filter_samples(controls[:,1],170)
    register = Register(dict(enumerate(POINTS)))
    values, errors = [], []
    for phase in np.arange(9)*2*np.pi/9:
        seq = Sequence(register, AnalogDevice)
        seq.declare_channel("global","rydberg_global")
        for a,d in data["commands"]:
            seq.add(Pulse.ConstantPulse(20,a,d,0.),"global")
        seq.delay(560,"global")
        for a,d in reversed(REVERSE):
            seq.add(Pulse.ConstantPulse(80,a/1e9,d/1e9,float(phase)),"global")
        seq.delay(180,"global")
        duration = seq.get_duration(include_fall_time=True)
        if duration != 6000:
            raise ValueError(f"unexpected duration {duration}")
        samples = sample(seq,modulation=True,extended_duration=6000).channel_samples["global"]
        expected = amp*np.exp(1j*np.where(np.arange(6000)<1330,0.,phase))
        observed = samples.amp.as_array()*np.exp(1j*samples.phase.as_array())
        errors.append(float(max(abs(expected-observed).max(),abs(det-samples.det.as_array()).max())))
        config = QutipBackendV2.default_config.with_changes(with_modulation=True)
        state = QutipBackendV2(seq,config=config).run().final_state
        values.append(float(state.bitstring_probabilities(cutoff=0.).get("00000000",0.)))
    diff = float(np.max(np.abs(np.array(values)-data["probabilities"])))
    print(json.dumps(dict(duration_ns=6000,max_sample_error=max(errors),max_solver_delta=diff,
                          probabilities=values,mean=float(np.mean(values)),
                          bias=float(np.mean(values)-data["truth"])),indent=2,allow_nan=False))
    if max(errors)>1e-8 or diff>5e-5:
        raise ArithmeticError("independent sequence disagreement")


if __name__=="__main__":
    main()
