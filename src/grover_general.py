"""
Generalized Grover search.
Build an oracle for any target bitstring and run the optimal number of iterations.
"""
import math
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def build_oracle(target: str) -> QuantumCircuit:
    """Oracle that flips the phase of |target>. target is a bitstring like '101'."""
    n = len(target)
    qc = QuantumCircuit(n, name=f"Oracle({target})")

    # Qiskit prints bitstrings with qubit 0 on the right, so reverse the string
    # so position i in the reversed string corresponds to qubit i.
    zero_positions = [i for i, b in enumerate(reversed(target)) if b == '0']

    if zero_positions:
        qc.x(zero_positions)

    # Multi-controlled Z = H on last qubit, MCX, H on last qubit
    qc.h(n - 1)
    if n == 1:
        qc.z(0)
    else:
        qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)

    if zero_positions:
        qc.x(zero_positions)

    return qc


def build_diffuser(n: int) -> QuantumCircuit:
    qc = QuantumCircuit(n, name="Diffuser")
    qc.h(range(n))
    qc.x(range(n))
    qc.h(n - 1)
    if n == 1:
        qc.z(0)
    else:
        qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)
    qc.x(range(n))
    qc.h(range(n))
    return qc


def optimal_iterations(n: int, marked: int = 1) -> int:
    """
    Optimal Grover iterations. Uses floor, not round, because over-rotating
    past the target hurts success probability more than stopping just short.
    """
    N = 2 ** n
    return max(1, math.floor((math.pi / 4) * math.sqrt(N / marked)))

def grover(target: str, iterations: int | None = None) -> QuantumCircuit:
    n = len(target)
    if iterations is None:
        iterations = optimal_iterations(n)

    qc = QuantumCircuit(n, n)
    qc.h(range(n))

    oracle = build_oracle(target)
    diffuser = build_diffuser(n)
    for _ in range(iterations):
        qc.compose(oracle, inplace=True)
        qc.compose(diffuser, inplace=True)

    qc.measure(range(n), range(n))
    return qc


def run(target: str, shots: int = 4096):
    qc = grover(target)
    sim = AerSimulator()
    counts = sim.run(transpile(qc, sim), shots=shots).result().get_counts()
    return qc, counts


if __name__ == "__main__":
    for tgt in ["11", "101", "1011", "10110"]:
        qc, counts = run(tgt)
        n = len(tgt)
        iters = optimal_iterations(n)
        top = max(counts, key=counts.get)
        success = counts.get(tgt, 0) / sum(counts.values())
        print(f"n={n}  target={tgt:>6}  iterations={iters}  "
              f"top_result={top:>6}  success_prob={success:.3f}")