# Visualization and Performance Analysis of Grover's Quantum Search Algorithm Using Qiskit

A summer research internship project implementing and analyzing **Grover's Quantum Search Algorithm** using IBM's Qiskit framework. Includes classical–quantum complexity comparison and execution on real IBM Quantum hardware (`ibm_marrakesh`, 156-qubit Heron r2 processor).

---

## Project Overview

Classical search of an unsorted database of `N` items requires `O(N)` queries on average. Grover's algorithm achieves `O(√N)` — a quadratic speedup — using quantum superposition and amplitude amplification. This project implements Grover's algorithm in Qiskit, visualizes the amplitude-amplification process, benchmarks it against classical search, and executes it on a real quantum processor.

### Key Results

| Result | Value |
|---|---|
| 2-qubit Grover (simulator) | 100.0% success |
| 2-qubit Grover (`ibm_marrakesh` hardware) | 97.6% success |
| 10-qubit Grover (simulator, N=1024) | 100.0% success in 25 iterations vs. 512 classical |
| Speedup at n=10 | ~20× fewer queries |

---

## Repository Structure

```
Grover_Project/
├── src/
│   ├── grover_2qubit.py        # Basic 2-qubit Grover (search for |11⟩)
│   ├── grover_general.py       # Generalized n-qubit Grover for any target
│   ├── visualize.py            # Histogram, amplification curve, circuit diagram
│   ├── benchmark.py            # Classical vs quantum complexity + measured runs
│   ├── ibm_test.py             # Test IBM Quantum connection, list backends
│   └── grover_hardware.py      # Run on real IBM hardware, compare with simulator
├── graphs/                     # Generated plots (PNG)
│   ├── grover_2qubit.png
│   ├── histogram_1011.png
│   ├── amplification_10110.png
│   ├── circuit_101.png
│   ├── classical_vs_quantum.png
│   └── simulator_vs_hardware.png
├── results/
│   └── benchmark.csv           # Measured success probabilities and timings
├── report/
│   └── report.pdf              # Final research report
├── requirements.txt
└── README.md
```

---

## Setup

### Prerequisites
- Python 3.11 (Qiskit does not yet support 3.13)
- Windows, macOS, or Linux

### Installation

```bash
# Clone or download this project, then:
cd Grover_Project

# Create and activate a virtual environment
python -m venv venv
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Optional: IBM Quantum hardware access

To run circuits on real IBM Quantum processors:

1. Create a free account at https://quantum.cloud.ibm.com/
2. Generate an API key at https://cloud.ibm.com/iam/apikeys
3. Copy your instance CRN from the IBM Quantum Platform dashboard
4. Save credentials locally:

```python
from qiskit_ibm_runtime import QiskitRuntimeService
QiskitRuntimeService.save_account(
    channel="ibm_cloud",
    token="YOUR_API_KEY",
    instance="YOUR_CRN",
    name="grover",
    overwrite=True,
)
```

---

## Usage

### Phase 3 — Basic 2-qubit Grover
```bash
python src/grover_2qubit.py
```
Searches the 4-element database for `|11⟩`. Outputs a circuit diagram and saves a histogram to `graphs/`.

### Phase 4 — Generalized n-qubit Grover
```bash
python src/grover_general.py
```
Runs Grover for targets `|11⟩`, `|101⟩`, `|1011⟩`, `|10110⟩` and prints success probabilities.

### Phase 5 — Visualization
```bash
python src/visualize.py
```
Generates three figures: a measurement histogram, the amplitude-amplification curve (probability vs iterations), and a rendered circuit diagram.

### Phase 6 — Classical vs Quantum Benchmark
```bash
python src/benchmark.py
```
Produces the log-scale complexity comparison plot and a CSV table of measured success probabilities and simulation times for n=2 through n=10.

### Phase 7 — Real Hardware Execution
```bash
python src/ibm_test.py             # Verify connection, list available backends
python src/grover_hardware.py      # Run 2-qubit Grover on least-busy backend
```

---

## How Grover's Algorithm Works

The algorithm consists of two repeating components:

1. **Oracle** — a quantum sub-circuit that flips the phase of the marked state `|target⟩` while leaving all other states unchanged.
2. **Diffuser** — reflects all state amplitudes about their average, amplifying the marked state's amplitude.

After applying these `r ≈ (π/4)·√N` times, measurement yields the target state with high probability.

The optimal iteration count uses `floor()`, not `round()`, since over-rotation past the target is worse than stopping just short.

---

## Technologies

| Tool | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Qiskit 2.x | Quantum circuit framework |
| Qiskit Aer | Local high-performance simulator |
| Qiskit IBM Runtime | Cloud access to IBM Quantum hardware |
| Matplotlib | Plotting and circuit visualization |
| NumPy | Numerical computation |

---

## References

1. Grover, L. K. (1996). *A fast quantum mechanical algorithm for database search.* https://arxiv.org/abs/quant-ph/9605043
2. Lipinski, M. & Hamilton, C. (2022). *A Geometric Interpretation of Grover's Search Algorithm.* https://arxiv.org/abs/2210.16809
3. IBM Quantum Documentation. https://docs.quantum.ibm.com/

---

## License

This project is for academic and educational purposes as part of a summer research internship.

## Author

G. Jagannadha Sathwik