"""Run public historical implementations without importing any answer key."""
import importlib.util
import inspect
from itertools import product
import json
from math import sqrt
import operator
from pathlib import Path
import subprocess
import sys
import time


def measure(fn):
    wall, cpu = time.perf_counter_ns(), time.process_time_ns()
    result = fn()
    return dict(data=result, wall_ns=time.perf_counter_ns()-wall,
                cpu_ns=time.process_time_ns()-cpu)


def check_blob(path, expected):
    actual = subprocess.check_output(["git", "hash-object", path], text=True).strip()
    if actual != expected:
        raise RuntimeError(f"source mismatch {path}: {actual}")


def pulser(revision):
    import numpy as np
    import qutip
    from pulser_simulation.qutip_state import QutipState

    check_blob(inspect.getfile(QutipState), {
        "before": "36eba76ca8e45718ff46b2a62bc94b828218d48f",
        "after": "c1a21144035ffdf4c93a3ab9bcf676fc0b58e4a0",
    }[revision])

    def sample(n, p, calls, shots):
        ket = sqrt(p)*qutip.basis(2, 0) + sqrt(1-p)*qutip.basis(2, 1)
        state = QutipState(qutip.tensor([ket]*n), eigenstates=("r", "g"))
        rows = []
        np.random.seed(0)
        for _ in range(calls):
            try:
                counts = state.sample(num_shots=shots)
            except (IndexError, ValueError) as error:
                return {"error": type(error).__name__}
            rows.append({s: operator.index(v) for s, v in counts.items()})
        return rows

    return {key: measure(lambda: sample(*args)) for key, args in {
        "tail": (8, .1, 2000, 1), "uniform1": (10, .5, 1, 1),
        "uniform2": (10, .5, 1, 2), "batch": (8, .1, 1, 2000),
    }.items()}


def qiskit(path):
    from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
    from qiskit.circuit import Qubit
    from qiskit.providers.basic_provider import BasicSimulator
    from qiskit.transpiler import PassManager
    from qiskit.transpiler.passes import OptimizeSwapBeforeMeasure

    check_blob(inspect.getfile(OptimizeSwapBeforeMeasure), "5af5a25d9f23f6ec95e148a3127b02e6fa31829d")
    check_blob(path, "27d451bc703d3597650f902d07b244184bff2dc6")
    spec = importlib.util.spec_from_file_location("fixed_pass", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    backend = BasicSimulator()

    def run(bits, transform):
        q, c = QuantumRegister(2, "q"), ClassicalRegister(1, "c")
        circuit = QuantumCircuit([Qubit()], q, c)
        for i, bit in enumerate(bits):
            if bit == "1":
                circuit.x(i)
        circuit.swap(q[0], q[1])
        circuit.measure(q[0], c[0])
        if transform is not None:
            circuit = PassManager([transform()]).run(circuit)
        wire = circuit.find_bit(circuit.data[-1].qubits[0]).index
        counts = backend.run(circuit, shots=1024, seed_simulator=12345).result().get_counts()
        return dict(wire=wire, counts=counts)

    outputs = {}
    for label, transform in [("source", None), ("before", OptimizeSwapBeforeMeasure),
                             ("after", module.OptimizeSwapBeforeMeasure)]:
        outputs[label] = {"".join(bits): measure(lambda: run(bits, transform))
                          for bits in product("01", repeat=3)}
    return outputs


if __name__ == "__main__":
    kind, arg, output = sys.argv[1:]
    records = {"pulser": pulser, "qiskit": qiskit}[kind](arg)
    Path(output).write_text(json.dumps(records, sort_keys=True))
