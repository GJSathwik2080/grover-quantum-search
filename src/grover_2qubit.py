"""
2-qubit Grover search for the state |11>.
Database size N=4, one marked item, one Grover iteration is optimal.
"""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def oracle_11():
    """Oracle that flips the sign of |11>. A CZ gate does exactly this."""
    qc = QuantumCircuit(2, name="Oracle")
    qc.cz(0, 1)
    return qc


def diffuser(n_qubits):
    """Standard Grover diffuser on n qubits."""
    qc = QuantumCircuit(n_qubits, name="Diffuser")
    qc.h(range(n_qubits))
    qc.x(range(n_qubits))
    qc.h(n_qubits - 1)
    qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)
    qc.x(range(n_qubits))
    qc.h(range(n_qubits))
    return qc


def grover_2qubit():
    n = 2
    qc = QuantumCircuit(n, n)
    qc.h(range(n))                                   # superposition
    qc.compose(oracle_11(), inplace=True)            # mark |11>
    qc.compose(diffuser(n), inplace=True)            # amplify
    qc.measure(range(n), range(n))
    return qc


if __name__ == "__main__":
    qc = grover_2qubit()
    print(qc.draw())

    sim = AerSimulator()
    counts = sim.run(transpile(qc, sim), shots=1024).result().get_counts()
    print("Measurement counts:", counts)

    plot_histogram(counts)
    plt.title("Grover 2-qubit: target |11>")
    plt.tight_layout()
    plt.savefig("graphs/grover_2qubit.png", dpi=150)
    plt.show()