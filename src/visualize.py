"""
Generate the three signature plots for the report:
  1. Probability histogram for one Grover run
  2. Amplitude amplification curve (success probability vs iterations)
  3. Circuit diagram saved as a PNG
"""
import os
import sys
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

# Make sure we can import from the same folder
sys.path.insert(0, os.path.dirname(__file__))
from grover_general import grover, run, optimal_iterations


# ---------- Plot 1: histogram ----------
def plot_run_histogram(target="1011"):
    qc, counts = run(target)
    plot_histogram(counts, title=f"Grover search for |{target}>")
    plt.tight_layout()
    out = f"graphs/histogram_{target}.png"
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"  saved {out}")


# ---------- Plot 2: amplitude amplification ----------
def _equal_superposition(n):
    qc = QuantumCircuit(n, n)
    qc.h(range(n))
    qc.measure(range(n), range(n))
    return qc


def plot_amplification(target="10110", max_iters=12, shots=4096):
    sim = AerSimulator()
    probs = []
    for k in range(0, max_iters + 1):
        qc = _equal_superposition(len(target)) if k == 0 else grover(target, iterations=k)
        counts = sim.run(transpile(qc, sim), shots=shots).result().get_counts()
        probs.append(counts.get(target, 0) / shots)

    opt = optimal_iterations(len(target))

    plt.figure(figsize=(9, 5))
    plt.plot(range(max_iters + 1), probs, marker="o", linewidth=2)
    plt.axvline(opt, color="red", linestyle="--", alpha=0.6,
                label=f"Optimal iterations = {opt}")
    plt.xlabel("Number of Grover iterations")
    plt.ylabel(f"Probability of measuring |{target}>")
    plt.title(f"Amplitude amplification (n={len(target)}, N={2**len(target)})")
    plt.ylim(0, 1.05)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    out = f"graphs/amplification_{target}.png"
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"  saved {out}")


# ---------- Plot 3: circuit diagram ----------
def plot_circuit(target="101"):
    qc = grover(target)
    fig = qc.draw("mpl", fold=-1)
    out = f"graphs/circuit_{target}.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  saved {out}")


if __name__ == "__main__":
    os.makedirs("graphs", exist_ok=True)
    print("Generating plots...")
    plot_run_histogram("1011")
    plot_amplification("10110", max_iters=12)
    plot_circuit("101")
    print("Done. Check the graphs/ folder.")