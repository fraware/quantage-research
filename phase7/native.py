"""Confirm the frozen pair under the pinned AFM notebook's native ideal backend."""
from hashlib import sha256
from pathlib import Path
import json
import sys
import numpy as np
from phase6.current import NEEL, SQUARE, spatial
from phase6.science import _ring_weights
from phase7.contract import weights
from phase7.screen import BITS, OMEGA, matrices, scores, simulate

RUN = Path("runs/20261223-phase-vii")
PINS = {7: '6507d520107b8250ec5ea38b56255af62f9505c3d4cd584e345461ccacb88484',
        10: 'e99010c8a697e5163a9be2be7f5faf0dad6c2f50c9737ee1ee971b39850a4e96',
        12: '95110ea95c4d5c41fa08807287145384788e752dbdf2d16cfa87f375a902bb31',
        15: 'aff38bbbb2bed0b5ca37fb3c42f18e07ed3f083d5b5d57a4fdbbdb0e0470c4f1',
        18: 'aa2656b3e2365db74c84d9cd60316c865a508279ac6ee3582ec5db7e156ce1b5',
        20: '6759beb65bb95c35645ea9ef3fb4a1e3379ff3641256dc779e93019d0aaa426a',
        22: '4bcad676ee4232d3c63aedc9b1fea8b275d28a166f440ea61e25687fc0c9e24b',
        27: 'f0d9b9000f10030c0f526522fc6e8bb8ec482183ea52ecf27891f2bebc752f8c',
        29: '7da7a13d4929187b1ec646fef6ac975a6ab717625d19cff8f893d5b01f3f0c4b',
        33: '460a1084bca8979e046a041422927cb8ad6edc0f06517476e9f05484fedd21b9',
        39: '8903719b9ba23378e0f5a43c267bb84743a64cac4c355d3598d3b8fcb37fe38b'}
SELECTION = "ad785c776c3f2278e885c813031c644c05d6a6ed1b9cee04b685fb6207080cef"


def notebook(root):
    import qutip
    from pulser import Pulse, Register, Sequence
    from pulser.devices import AnalogDevice
    from pulser.waveforms import InterpolatedWaveform

    path = root/"tutorials"/(NEEL[0]+".ipynb")
    cells = json.loads(path.read_bytes())["cells"]
    code = {}
    for i,digest in PINS.items():
        cell = cells[i]
        text = "".join(cell["source"])
        if cell["cell_type"] != "code" or sha256(text.encode()).hexdigest() != digest:
            raise ValueError(f"unreviewed cell {i}")
        code[i] = text
    # Omit plotting, random parameter initialisation and the optimizer itself.
    code[10] = code[10].split("reg.draw()")[0]
    code[20] = code[20].split("# Random instance")[0]
    code[39] = code[39].split("n_r =")[0]
    env = dict(np=np,qutip=qutip,Pulse=Pulse,Sequence=Sequence,Register=Register,
               AnalogDevice=AnalogDevice,InterpolatedWaveform=InterpolatedWaveform)
    for i in (7,10,12,15,18,20,22,29,39):
        exec(compile(code[i],f"notebook:{i}","exec"),env)
    np.testing.assert_allclose(env["coords"],5*np.array(SQUARE))
    np.testing.assert_allclose(env["Omega_max"],OMEGA)
    return env


def selection():
    raw = (RUN/"selection.json").read_bytes()
    if sha256(raw).hexdigest()!=SELECTION:
        raise ValueError("preselected pulses changed")
    return np.array(json.loads(raw)["normalized"])


def evaluate(root, output):
    from pulser_simulation import QutipBackendV2
    env = notebook(root)
    params = selection()
    terms = [spatial(positive_only=False),spatial(positive_only=True),
             _ring_weights(12,range(-6,7),4)]
    w = matrices(weights(root))
    np.testing.assert_allclose(w,matrices(terms),rtol=0,atol=1e-14)
    np.random.seed(71224)
    raw, samples, physical = [], [], []
    for z in params:
        p = z*OMEGA*np.array([1]*3+[2]*3)
        if not all(lo<=x<=hi for x,(lo,hi) in zip(p,env["bounds"],strict=True)):
            raise ValueError("parameters outside notebook bounds")
        seq = env["Sequence"](env["reg"],env["device"])
        seq.declare_channel("ising","rydberg_global")
        seq.add(env["create_interp_pulse"](p[:3],p[3:]),"ising")
        if seq.get_duration()!=1000:
            raise ValueError("unexpected sequence duration")
        physical.append(p.tolist())
        state = QutipBackendV2(seq).run().final_state
        dist = state.bitstring_probabilities(cutoff=0.)
        prob = np.array([dist.get(format(i,"012b"),0.) for i in range(4096)])
        if not np.all(prob>=0) or abs(prob.sum()-1)>1e-6:
            raise ValueError("invalid native probabilities")
        prob /= prob.sum()
        raw.append(prob)
        sample = state.sample(num_shots=1000)
        samples.append([int(sample.get(format(i,"012b"),0)) for i in range(4096)])
        actual = env["get_neel_structure_factor"](env["reg"],state.to_qobj())
        np.testing.assert_allclose(scores(prob[None,:],w)[0][0,2],actual,atol=1e-5)
        print("PULSE",p.tolist(),actual,flush=True)
    raw = np.array(raw)
    samples = np.array(samples)
    if not np.all(samples.sum(1)==1000):
        raise ValueError("incorrect sample count")
    np.savez_compressed(output/"native.npz",probabilities=raw,counts=samples)
    estimate = simulate(params,steps=1000)
    pop,se = scores(raw,w)
    baseline = json.loads((RUN/"native.json").read_text())
    np.testing.assert_allclose(pop,baseline["population"],rtol=0,atol=1e-4)
    observed = scores(samples/1000,w)[0]
    # Paired repetitions use common shots across definitions, independent across pulses.
    rng = np.random.default_rng(71225)
    repetitions = 2000
    success = 0
    for _ in range(repetitions//50):
        pair = [scores(rng.multinomial(1000,p,size=50)/1000,w)[0] for p in raw]
        success += int(np.all((pair[0]-pair[1])*[1,1,-1]>0,axis=1).sum())
    report = dict(physical=physical,population=pop.tolist(),se=se.tolist(),
                  single_sample=observed.tolist(),joint_reversals=success,
                  repetitions=repetitions,refined=scores(estimate,w)[0].tolist(),
                  total_variation=(abs(raw-estimate).sum(1)/2).tolist())
    print("REPORT",json.dumps(report,sort_keys=True),flush=True)
    (output/"native.json").write_text(json.dumps(report,indent=2)+"\n")
    if not np.all((pop[0]-pop[1])*[1,1,-1]>0):
        raise ValueError("population reversal failed")


if __name__=="__main__":
    evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
