"""Independent ideal reconstructions after transfer review. No corpus execution."""
import json
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFTGate
from qiskit.quantum_info import Statevector


def experiment(n, angle, gate, inverse_angles=None):
    """Use literal repeated powers and return counting probabilities in integer order."""
    circuit = QuantumCircuit(n+1)
    circuit.ry(float(angle), n)
    circuit.h(range(n))
    if inverse_angles is None:
        for i in range(n):
            for _ in range(1 << i):
                if gate == 'x':
                    circuit.cx(i, n)
                else:
                    circuit.cp(float(gate), i, n)
        circuit.append(QFTGate(n).inverse(), range(n))
    else:
        circuit.cz(0,n)
        phases = iter(inverse_angles)
        for i in range(n//2):
            circuit.swap(i,n-i-1)
        for j in range(n):
            for i in range(j):
                circuit.cp(next(phases),i,j)
            circuit.h(j)
    return Statevector.from_instruction(circuit).probabilities(list(range(n)))


def check():
    unit = np.eye(8)
    def same(p,q):
        np.testing.assert_allclose(p,q,rtol=0,atol=2e-12)
    same(experiment(3,np.pi,np.pi/4), unit[1])
    for angles in [(-np.pi/2,-np.pi/4,-np.pi/2),(0.,0.,0.),(1.2,.2,1.3),(-1.,5.,.8)]:
        same(experiment(3,np.pi,None,angles),unit[4])
    same(experiment(3,np.pi,np.pi),unit[4])
    same(experiment(3,np.pi,'x'),(unit[0]+unit[4])/2)
    for n in range(1,6):
        for theta in np.arange(16)*np.pi/8:
            p,q = (experiment(n,theta,g) for g in (np.pi,'x'))
            for v, component in [(p,np.cos(theta)),(q,np.sin(theta))]:
                ref = np.zeros(2**n)
                ref[0],ref[2**(n-1)] = (1+component)/2,(1-component)/2
                same(v,ref)
            if np.isclose(theta,7*np.pi/4):
                same(np.linalg.norm(p-q,1)/2, 1/np.sqrt(2))
    return dict(C06='001', C07_angles_checked=4, C08_code={'100':1},
                C08_comment={'000':0.5,'100':0.5}, paired_probes=80)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
