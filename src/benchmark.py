"""
Phase 6 — Classical vs Quantum performance.
  Part A: Theoretical complexity O(N) vs O(sqrt(N)) (clean plot).
  Part B: Measured simulation runs across n=2..10 (table + CSV).
"""
import os
import sys
import math
import time
import csv
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from grover_general import run, optimal_iterations


# ---------- Part A: theoretical complexity ----------
def plot_complexity():
    n_qubits = list(range(1, 21))
    N_values = [2 ** n for n in n_qubits]
    classical = [N / 2 for N in N_values]                       # expected linear-search queries
    quantum   = [(math.pi / 4) * math.sqrt(N) for N in N_values]

    plt.figure(figsize=(9, 5))
    plt.plot(n_qubits, classical, marker="o", label="Classical  O(N/2)")
    plt.plot(n_qubits, quantum,   marker="s", label="Grover     O(\u221AN)")
    plt.yscale("log")
    plt.xlabel("Number of qubits  (database size N = 2\u207F)")
    plt.ylabel("Expected queries (log scale)")
    plt.title("Classical vs Quantum search complexity")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.savefig("graphs/classical_vs_quantum.png", dpi=150)
    plt.close()
    print("  saved graphs/classical_vs_quantum.png")


# ---------- Part B: measured runs ----------
def benchmark_runs(n_min=2, n_max=10, shots=2048):
    rows = []
    print(f"\n{'n':>3} {'N':>8} {'iters':>6} {'success':>9} {'sim_time(s)':>12}")
    print("-" * 45)
    for n in range(n_min, n_max + 1):
        target = "1" * n
        iters = optimal_iterations(n)
        t0 = time.time()
        _, counts = run(target, shots=shots)
        dt = time.time() - t0
        succ = counts.get(target, 0) / sum(counts.values())
        print(f"{n:>3} {2**n:>8} {iters:>6} {succ:>9.3f} {dt:>12.3f}")
        rows.append([n, 2 ** n, iters, succ, round(dt, 4)])

    os.makedirs("results", exist_ok=True)
    with open("results/benchmark.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n_qubits", "N", "grover_iterations", "success_probability", "sim_time_s"])
        w.writerows(rows)
    print("\n  saved results/benchmark.csv")


if __name__ == "__main__":
    os.makedirs("graphs", exist_ok=True)
    print("Part A: theoretical complexity plot")
    plot_complexity()
    print("\nPart B: measured benchmark runs")
    benchmark_runs(n_min=2, n_max=10)
    print("\nDone.")