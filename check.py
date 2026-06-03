import qiskit
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

print("Qiskit version:", qiskit.__version__)

# Tiny circuit: Hadamard on 1 qubit, measure
qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)

sim = AerSimulator()
result = sim.run(transpile(qc, sim), shots=1000).result()
print("Counts:", result.get_counts())
print("✅ Everything works.")