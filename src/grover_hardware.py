"""
Run the 2-qubit Grover search for |11> on real IBM Quantum hardware
and compare with the local simulator.
"""
import os
import sys
import matplotlib.pyplot as plt
from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit.visualization import plot_histogram

sys.path.insert(0, os.path.dirname(__file__))
from grover_2qubit import grover_2qubit


def run_on_simulator(qc, shots=4096):
    sim = AerSimulator()
    return sim.run(transpile(qc, sim), shots=shots).result().get_counts()


def run_on_hardware(qc, shots=4096):
    service = QiskitRuntimeService(name="grover")
    backend = service.least_busy(operational=True, simulator=False)
    print(f"Using backend: {backend.name}  ({backend.num_qubits} qubits, "
          f"{backend.status().pending_jobs} jobs in queue)")

    # Real hardware only supports a limited gate set, so we transpile aggressively.
    qc_t = transpile(qc, backend, optimization_level=3)
    print(f"Transpiled circuit depth: {qc_t.depth()}")

    sampler = Sampler(mode=backend)
    print("Submitting job to IBM Quantum...")
    job = sampler.run([qc_t], shots=shots)
    print(f"Job ID: {job.job_id()}")
    print("Waiting for results (this may take 30s to a few minutes)...")

    result = job.result()
    # The classical register name in our circuit defaults to 'c'
    counts = result[0].data.c.get_counts()
    return counts, backend.name


def main():
    os.makedirs("graphs", exist_ok=True)
    qc = grover_2qubit()
    print("Circuit:")
    print(qc.draw())
    print()

    print("=" * 60)
    print("Running on local simulator (AerSimulator)...")
    print("=" * 60)
    sim_counts = run_on_simulator(qc)
    print(f"Simulator counts: {sim_counts}")

    print()
    print("=" * 60)
    print("Running on real IBM Quantum hardware...")
    print("=" * 60)
    hw_counts, backend_name = run_on_hardware(qc)
    print(f"Hardware counts: {hw_counts}")

    # Compute success probabilities
    total = sum(sim_counts.values())
    sim_success = sim_counts.get("11", 0) / total
    total = sum(hw_counts.values())
    hw_success = hw_counts.get("11", 0) / total

    print()
    print("=" * 60)
    print("Comparison")
    print("=" * 60)
    print(f"Simulator success P(|11>) = {sim_success:.3f}")
    print(f"Hardware  success P(|11>) = {hw_success:.3f}  (backend: {backend_name})")
    print(f"Noise penalty             = {(sim_success - hw_success):.3f}")

    # Side-by-side histogram
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    plot_histogram(sim_counts, ax=axes[0], title="AerSimulator (ideal)")
    plot_histogram(hw_counts,  ax=axes[1], title=f"{backend_name} (real hardware)")
    plt.tight_layout()
    plt.savefig("graphs/simulator_vs_hardware.png", dpi=150)
    plt.close()
    print("\nSaved graphs/simulator_vs_hardware.png")


if __name__ == "__main__":
    main()