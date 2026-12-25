"""Independent R02 mechanism experiment. No upstream module is imported."""
from fractions import Fraction
from math import comb
import json
import sys


def null_mean(n,shots):
    """Mean intersection mass for independent uniform multinomial draws."""
    d=2**n
    den=d**shots
    cdf=0
    loss=0
    for i in range(shots):
        cdf+=comb(shots,i)*(d-1)**(shots-i)
        loss+=cdf*(den-cdf)
    return 1-Fraction(d*loss,shots*den**2)


def emulate(n,noisy,repair,level):
    """Measure exact pre-readout probabilities in two bases after transpilation."""
    import numpy as np
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator
    from qiskit_aer.noise import NoiseModel, depolarizing_error
    noise=NoiseModel()
    if noisy:
        noise.add_all_qubit_quantum_error(depolarizing_error(.05,1),["h","x"])
        noise.add_all_qubit_quantum_error(depolarizing_error(.10,2),["cx"])
    sim=AerSimulator(method="density_matrix",noise_model=noise,max_parallel_threads=1)
    qc=QuantumCircuit(n,n)
    for i in range(1 if repair else n):
        qc.h(i)
    for i in range(n-1):
        qc.cx(i,i+1)
    qc.measure(range(n),range(n))
    # Keep compiler choices of the measured circuit. Inspect the state
    # directly before measurement, with ideal subsequent basis analysis.
    compiled=transpile(qc,sim,optimization_level=level,seed_transpiler=251225)
    compiled.remove_final_measurements()
    gates=[entry.operation.name for entry in compiled.data]
    compiled.save_density_matrix()
    result=sim.run(compiled,shots=1,seed_simulator=251225).result()
    if not result.success:
        raise ArithmeticError(result.status)
    rho=np.asarray(result.data(0)["density_matrix"])
    h=np.array([[1.]])
    for _ in range(n):
        h=np.kron(h,np.array([[1,1],[1,-1]])/np.sqrt(2))
    z=np.diag(rho).real
    x=np.diag(h@rho@h.T).real
    np.testing.assert_allclose(z.sum(),1,atol=1e-10)
    if not repair:
        np.testing.assert_allclose(z,1/(1<<n),atol=1e-10,rtol=0)
    return dict(gates=gates,Z=z.tolist(),X=x.tolist(),purity=float(np.trace(rho@rho).real),
                parity_x=float(np.trace(rho[:,::-1]).real))


def main():
    report={}
    for n in (2,3):
        data={"null_mean":float(null_mean(n,1024))}
        if "--native" in sys.argv:
            for level in (0,2):
                for repaired in (False,True):
                    clean,noisy=[emulate(n,k,repaired,level) for k in (False,True)]
                    tv={basis:.5*sum(abs(a-b) for a,b in zip(clean[basis],noisy[basis],strict=True))
                        for basis in ("X","Z")}
                    key=f"level{level}_"+("repair" if repaired else "original")
                    data[key]=dict(clean=clean,noisy=noisy,tv=tv)
        report[n]=data
    print(json.dumps(report,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
