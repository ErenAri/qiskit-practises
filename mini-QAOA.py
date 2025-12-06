from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler, EstimatorV2 as Estimator
from qiskit import QuantumCircuit
from qiskit.transpiler import generate_preset_pass_manager
from qiskit.quantum_info import SparsePauliOp
from qiskit.circuit.library import qaoa_ansatz
import numpy as np

service = QiskitRuntimeService()
backend = service.least_busy(
    operational=True,
    simulator=False,
    min_num_qubits=5,
)

def run_ghz():
    qc = QuantumCircuit(5)
    qc.h(0)
    for i in range(4):
        qc.cx(i, i + 1)
    qc.measure_all()

    pm = generate_preset_pass_manager(optimization_level=1, backend=backend)
    isa_circuit = pm.run(qc)

    sampler = Sampler(mode=backend)
    job = sampler.run([isa_circuit], shots=512)
    pub_result = job.result()[0]
    counts = pub_result.data.meas.get_counts()
    print("Backend:", backend.name)
    print("GHZ counts:", counts)

def run_qaoa():
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    observable = SparsePauliOp.from_sparse_list(
        [("ZZ", [i, j], 1.0) for i, j in edges],
        num_qubits=4,
    )

    circuit = qaoa_ansatz(observable, reps=1)
    param_values = np.random.rand(circuit.num_parameters)
    param_bindings = {p: v for p, v in zip(circuit.parameters, param_values)}

    pm = generate_preset_pass_manager(optimization_level=1, backend=backend)
    isa_circuit = pm.run(circuit)
    isa_observable = observable.apply_layout(isa_circuit.layout)
    estimator = Estimator(mode=backend)
    job = estimator.run([(isa_circuit, isa_observable, param_bindings)])
    pub_result = job.result()[0]
    print("QAOA expectation values:", pub_result.data.evs)
    print("QAOA standard errors:", pub_result.data.stds)

if __name__ == "__main__":
    run_ghz()
    run_qaoa()
