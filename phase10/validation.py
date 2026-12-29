"""Independent forward schedule emulator and diagnostic on Phase X selections."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from phase10.campaign import RUN
from phase10.robust import IDLE,STEP,REVERSE,UNIT
from phase10.device import COORDS
from phase10.repair_device import PHASES


def independent_row(gain):
    """Build Kronecker operators in the q0-most-significant ordering."""
    bits = np.array([list(map(int,format(w,"08b"))) for w in range(256)])
    z = bits.sum(1)
    drive = np.zeros((256,256))
    interaction = np.zeros(256)
    for i,point in enumerate(COORDS):
        drive += np.kron(np.kron(np.eye(2**i),[[0,1],[1,0]]),np.eye(2**(7-i)))
        for j in range(i):
            r = 5*np.linalg.norm(np.subtract(point,COORDS[j]))
            interaction += bits[:,i]*bits[:,j]*865723.02/r**6
    row = np.eye(256)[0]
    for a,d in REVERSE:
        h = np.diag(interaction-d/UNIT*z)+gain*a/(2*UNIT)*drive
        row = row@expm(-1j*STEP/1000*h)
    row = row*np.exp(-1j*IDLE/1000*interaction)
    return row[None,:]*np.exp(-1j*np.outer(PHASES,z))


def report():
    with np.load(RUN/"amplitudes.npz",allow_pickle=False) as data:
        psi = data["state"][2].reshape(-1,256)
    cat = np.zeros(256)
    cat[[85,170]] = 1/np.sqrt(2)
    truth = abs(psi@cat)**2
    checks = []
    limit = json.loads((RUN/"robust.json").read_text())["bound"]
    for gain in np.linspace(.99,1.01,17):
        rows = independent_row(gain)
        diff = rows.conj().T@rows/9 - np.outer(cat,cat)
        norm = float(abs(np.linalg.eigvalsh(diff)).max())
        prob = abs(psi@rows.T)**2
        error = float(abs(prob.mean(1)-truth).max())
        if not error<=norm+1e-12 or not norm<=limit+1e-12:
            raise ValueError("matrix check failed")
        checks.append([float(gain),norm,error])
    return checks


def emulate(root):
    """Two distinct Phase IX controls. Native global channel, modulation disabled."""
    from phase10.device import inputs,notebook
    from pulser_simulation import QutipBackendV2
    env = notebook(root)
    reg = env["Register"]({i:xy for i,xy in enumerate(5*np.array(COORDS,float))})
    config = QutipBackendV2.default_config.with_changes(with_modulation=False)
    pulses,psi = inputs()
    samples = []
    for p in pulses[:2]:
        probs = []
        for phase in PHASES:
            seq = env["Sequence"](reg,env["device"])
            seq.declare_channel("ising","rydberg_global")
            seq.add(env["create_interp_pulse"](p[:3],p[3:]),"ising")
            seq.delay(IDLE,"ising")
            for a,d in reversed(REVERSE):
                seq.add(env["Pulse"].ConstantPulse(STEP,a/UNIT,d/UNIT,float(phase)),"ising")
            if seq.get_duration()!=1000+IDLE+STEP*len(REVERSE):
                raise ValueError("duration")
            state = QutipBackendV2(seq,config=config).run().final_state
            probs.append(float(state.bitstring_probabilities(cutoff=0.).get("00000000",0.)))
        samples.append(probs)
    expected = abs(psi[:2]@independent_row(1).T)**2
    truth = abs(psi[:2,85]+psi[:2,170])**2/2
    return dict(probabilities=samples,max_difference=float(abs(samples-expected).max()),
                errors=(np.mean(samples,axis=1)-truth).tolist())


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--native",type=Path)
    args = parser.parse_args()
    print(json.dumps(emulate(args.native) if args.native else report(),indent=2))
