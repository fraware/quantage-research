"""Independent post-review reconstructions. No input Python executed."""
import json
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Pauli
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, phase_damping_error
from qiskit_aer.noise.noiseerror import NoiseError


def state(circuit, noise):
    qc = circuit.copy()
    qc.remove_final_measurements()
    qc.save_density_matrix()
    sim = AerSimulator(method="density_matrix")
    result = sim.run(qc, noise_model=noise, shots=1, seed_simulator=271213).result()
    if not result.success:
        raise ArithmeticError(result.status)
    return result.data(0)["density_matrix"]


def moment(rho, op):
    return float(rho.expectation_value(Pauli(op)).real)


def arity():
    try:
        NoiseModel().add_all_qubit_quantum_error(depolarizing_error(.2,1),["h","cx"])
    except NoiseError as exc:
        return str(exc)
    raise AssertionError("A02 accepted unexpected arity")


def sensor():
    rows = []
    for decay in [1.,.75,.5,.25,.125]:
        p = .75*(1-decay)
        model = NoiseModel()
        if p:
            model.add_all_qubit_quantum_error(depolarizing_error(p,1),["h","x","z"])
            model.add_all_qubit_quantum_error(depolarizing_error(p,2),["cx"])
        for x,z in [(0,0),(0,1),(1,0),(1,1)]:
            qc = QuantumCircuit(2,2)
            qc.h(0)
            qc.cx(0,1)
            if x:
                qc.x(1)
            if z:
                qc.z(0)
            qc.measure([0,1],[0,1])
            rho = state(qc,model)
            observed = moment(rho,"ZZ")
            corrected = (-1)**x*(1-p)**(1+x+z)
            np.testing.assert_allclose(observed,corrected,atol=1e-12,rtol=0)
            rows.append(dict(decay=decay,x=x,z=z,claimed=(-1)**x*decay,
                             model=corrected,aer=observed))
    return rows


def compilation():
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(.001,1),["rz","sx","x"])
    nm.add_all_qubit_quantum_error(depolarizing_error(.01,2),["cx"])
    backend = AerSimulator(noise_model=nm,seed_simulator=123)
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0,1)
    qc.measure_all()
    compiled = transpile(qc,backend,seed_transpiler=123)
    result = {}
    for key,c in [("before",qc),("after",compiled)]:
        tv = float(sum(state(c,nm).probabilities()[1:3]))
        result[key] = dict(gates=[e.operation.name for e in c.data],odd_mass=tv)
        if abs(tv-.005)>1e-12:
            raise ArithmeticError(result)
    return result


def sweep():
    model = NoiseModel()
    model.add_all_qubit_quantum_error(depolarizing_error(.01,1),["h","id"])
    model.add_all_qubit_quantum_error(depolarizing_error(.02,2),["cx"])
    backend = AerSimulator(method="density_matrix")
    out = []
    for n in (1,2):
        qc = QuantumCircuit(n,1)
        qc.h(0)
        if n==2:
            qc.cx(0,1)
        for i in range(n):
            qc.id(i)
        qc.measure(0,0)
        checks = []
        for seed in range(12):
            c = transpile(qc,backend,seed_transpiler=seed)
            rho = state(c,model)
            observed = moment(rho,"I"*(n-1)+"Z")
            if abs(observed)>1e-12:
                raise ArithmeticError(observed)
            checks.append(dict(gates=[e.operation.name for e in c.data],z=observed))
        # Control experiment: explicit independent phase damping on each site
        # and a phase-sensitive observable, keeping background noise fixed.
        changes = []
        for t in np.linspace(0,5,12):
            c = qc.remove_final_measurements(inplace=False)
            for i in range(n):
                c.append(phase_damping_error(1-np.exp(-2*t/n)).to_instruction(),[i])
            rho = state(c,model)
            changes.append([moment(rho,"I"*(n-1)+"Z"),moment(rho,"X"*n)])
        a = np.array(changes)
        assert a[0,1]>.8
        np.testing.assert_allclose(a[:,0],0,atol=1e-12)
        np.testing.assert_allclose(a[:,1]/a[0,1],np.exp(-np.linspace(0,5,12)),atol=1e-12,rtol=0)
        out.append(dict(n=n,original=checks,control=changes))
    return out


if __name__=="__main__":
    print(json.dumps(dict(A02=arity(),A03=sensor(),A07=compilation(),A08=sweep()),
                     indent=2,allow_nan=False))
