"""
Test connection to IBM Quantum and list available backends.
"""
from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService(name="grover")
print("Connected to IBM Quantum.\n")

print("Available backends:")
for backend in service.backends():
    status = backend.status()
    print(f"  {backend.name:<25}  qubits={backend.num_qubits:<4}  "
          f"operational={status.operational}  pending_jobs={status.pending_jobs}")

print("\nLeast busy real device:")
least_busy = service.least_busy(operational=True, simulator=False)
print(f"  -> {least_busy.name}  ({least_busy.num_qubits} qubits, "
      f"{least_busy.status().pending_jobs} jobs in queue)")