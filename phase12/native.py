"""Third check using Qiskit OpenQASM parsing and Aer density matrices."""
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from qiskit import qasm2
from qiskit.quantum_info import Pauli, DensityMatrix
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error


def run():
    root = Path(__file__).resolve().parents[1]
    cases = json.loads((root/"phase12/examples.json").read_text())
    rows = json.loads((root/"runs/20261227-phase-xii/verification.json").read_text())["transfer"]
    noise = NoiseModel()
    noise.add_all_qubit_quantum_error(depolarizing_error(.05,1), ["h","s","x"])
    noise.add_all_qubit_quantum_error(depolarizing_error(.10,2), ["cx"])
    backend = AerSimulator(method="density_matrix",noise_model=noise)
    for case, row in zip(cases,rows,strict=True):
        assert case["id"] == row["id"]
        if "abstain" in row:
            continue
        circuit = qasm2.loads(case["source"],include_path=())
        gates, wires = [], {}
        for step in circuit.data:
            qs = [circuit.find_bit(q).index for q in step.qubits]
            op = step.operation.name
            if op == "measure":
                wires[str(qs[0])] = circuit.find_bit(step.clbits[0]).index
            else:
                assert op in ("h","x","s","cx")
                gates.append([op,*qs])
        assert gates == row["gates"] and wires == row["measurement"]
        circuit.remove_final_measurements()
        clean = DensityMatrix.from_instruction(circuit)
        circuit.save_density_matrix()
        result = backend.run(circuit,shots=1,seed_simulator=271226).result()
        if not result.success:
            raise RuntimeError(result.status)
        dirty = DensityMatrix(result.data(0)["density_matrix"])
        tv = abs(clean.probabilities()-dirty.probabilities()).sum()/2
        probe = row["probe"]
        p = Pauli(probe["parity"][::-1])
        gap = abs(clean.expectation_value(p)-dirty.expectation_value(p))/2
        assert abs(tv-float(Fraction(row["tv_z"]))) < 1e-11
        assert abs(gap-float(Fraction(probe["event_gap"]))) < 1e-11
        print(row["id"], "Z TV",float(tv),"probe gap", float(gap))


if __name__ == "__main__":
    run()
