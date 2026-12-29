"""Fresh-register emulation of filtered readout on four fixed input states."""
import argparse
import json

import numpy as np

from phase10.device import inputs, COORDS, TARGET
from phase10.robust import REVERSE, UNIT

IDLE = 352
GUARD = 180
DURATION = 80
N = IDLE + GUARD + 54*DURATION
RISE = 85


def filtered(reverse):
    """Independent 1 ns Pulser 1.9 Gaussian response, zero end values."""
    commands = np.array(reverse[::-1], float)/UNIT
    signals = np.pad(np.repeat(commands, DURATION, axis=0), ((IDLE, GUARD),(0,0)))
    if signals.shape != (N,2):
        raise ValueError("unexpected control shape")
    result = []
    for i, x in enumerate(signals.T):
        y = np.pad(x, RISE*(1+i))
        fc = .008/np.sqrt(2*np.log(2))
        response = np.exp(-(np.fft.fftfreq(len(y))/fc)**2)
        out = np.fft.ifft(np.fft.fft(y)*response).real
        result.append(out[i*RISE:i*RISE+N])
    return np.array(result).T


def probes():
    """Two frozen preparation states and the exact even and odd cats."""
    _,states = inputs()
    cat = TARGET.astype(float)/np.sqrt(2)
    odd = cat.copy()
    odd[170] *= -1
    return np.vstack([states[:2],cat,odd])


def run(reverse):
    import qutip
    from pulser import Pulse, Register, Sequence
    from pulser.devices import AnalogDevice
    from pulser.sampler import sample
    from pulser_simulation import QutipBackendV2
    from pulser_simulation.qutip_state import QutipState

    pulses = filtered(reverse)
    states = probes()
    reg = Register({i:xy for i,xy in enumerate(5*np.array(COORDS,float))})
    rows = []
    discrepancy = 0.
    for phase in np.arange(9)*2*np.pi/9:
        seq = Sequence(reg, AnalogDevice)
        seq.declare_channel("ising","rydberg_global")
        seq.delay(IDLE,"ising")
        for a,d in reversed(reverse):
            seq.add(Pulse.ConstantPulse(DURATION,a/UNIT,d/UNIT,float(phase)), "ising")
        seq.delay(GUARD,"ising")
        duration = seq.get_duration(include_fall_time=True)
        if duration != N:
            raise ValueError(f"unexpected total duration {duration}")
        samples = sample(seq, modulation=True, extended_duration=N).channel_samples["ising"]
        native = np.column_stack((samples.amp.as_array(),samples.det.as_array()))
        discrepancy = max(discrepancy,float(abs(native-pulses).max()))
        phase_error = np.max(abs(native[:,0]*(np.exp(1j*samples.phase.as_array())-np.exp(1j*phase))))
        if phase_error > 1e-8 or discrepancy > 1e-7:
            raise ValueError(f"waveform mismatch {phase_error}, {discrepancy}")
        results = []
        for psi in states:
            ket = qutip.Qobj(psi[::-1].copy(),dims=[[2]*8,[1]*8])
            initial = QutipState(ket,eigenstates=("r","g"))
            config = QutipBackendV2.default_config.with_changes(
                initial_state=initial, with_modulation=True)
            out = QutipBackendV2(seq,config=config).run().final_state
            results.append(float(out.bitstring_probabilities(cutoff=0.).get("00000000",0.)))
        rows.append(results)
    truth = abs(states[:,TARGET].sum(1))**2/2
    estimate = np.mean(rows,axis=0)
    return dict(order=["signed","periodic","even","odd"], max_waveform_delta=discrepancy,
                duration_ns=N, by_phase=rows, truth=truth.tolist(),
                estimate=estimate.tolist(), errors=(estimate-truth).tolist())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repair",action="store_true")
    args = parser.parse_args()
    if args.repair:
        from phase11.filter_design import REVERSE
    print(json.dumps(run(REVERSE), indent=2, allow_nan=False))
