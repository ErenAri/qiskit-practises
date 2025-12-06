# Qiskit Practices – IBM Quantum Connection & Mini-QAOA

This repository demonstrates how to connect to IBM Quantum hardware (e.g. **ibm_fez**, a 156-qubit Heron r2 processor) and run basic quantum experiments using Qiskit 2.x and the IBM Runtime primitives.

---

## Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.10+ |
| qiskit | ~2.1.1 |
| qiskit-ibm-runtime | ~0.40.1 |

Install dependencies:

```bash
pip install "qiskit[all]~=2.1.1" "qiskit-ibm-runtime~=0.40.1"
```

---

## Connecting to IBM Quantum

### 1. Obtain credentials

1. Log in to [IBM Quantum Platform](https://quantum.ibm.com/).
2. Copy your **API token** from the dashboard.
3. Locate the **CRN** (Cloud Resource Name) of your instance – it looks like:
   ```
   crn:v1:bluemix:public:quantum-computing:<region>:a/<account-id>:<instance-id>::<instance-name>
   ```

### 2. Configure environment

Create a `.env` file (or set shell environment variables):

```dotenv
IBM_QUANTUM_CHANNEL=ibm_quantum_platform
IBM_QUANTUM_TOKEN=<your-api-token>
IBM_QUANTUM_INSTANCE=<full-crn-including-instance-name>
IBM_QUANTUM_SET_AS_DEFAULT=true
IBM_QUANTUM_OVERWRITE=true
```

### 3. Persist credentials

Run the helper script once to save the account locally:

```bash
python save.py
```

Credentials are stored in `~/.qiskit/qiskit-ibm.json` and will be loaded automatically on subsequent runs.

---

## What the Project Does

### `mini-QAOA.py`

This script showcases two experiments executed on a real IBM Quantum backend:

#### 1. GHZ State Preparation

Creates a 5-qubit Greenberger–Horne–Zeilinger (GHZ) state:

$$
|\text{GHZ}\rangle = \frac{1}{\sqrt{2}}\bigl(|00000\rangle + |11111\rangle\bigr)
$$

The circuit applies a Hadamard gate followed by a chain of CNOT gates, then measures all qubits. The ideal outcome is an equal superposition of `00000` and `11111`.

#### 2. QAOA for Max-Cut

Implements a single-layer Quantum Approximate Optimization Algorithm (QAOA) targeting a 4-node graph:

```
0 ── 1
│    │
2 ── 3
```

The cost Hamiltonian sums $Z_i Z_j$ terms over each edge. QAOA prepares a parameterised ansatz and the **Estimator** primitive returns the expectation value $\langle \psi | H_C | \psi \rangle$, which approximates the Max-Cut objective.

---

## Running on IBM Quantum Hardware

```bash
python mini-QAOA.py
```

The script automatically selects the **least busy** real backend with at least 5 qubits. In practice this is often **ibm_fez** or another Heron-class processor.

Sample output:

```
Backend: ibm_fez
GHZ counts: {'00000': 247, '11111': 253, ...}
QAOA expectation values: [-1.234]
QAOA standard errors: [0.045]
```

---

## Results

**GHZ Experiment** – Executed on **ibm_fez** (December 6, 2025)

512 shots, execution time: ~2 seconds

### Measurement Counts

| Bitstring | Counts |
|-----------|--------|
| `00000`   | 224    |
| `11111`   | 226    |
| `11110`   | 18     |
| `01111`   | 8      |
| `10000`   | 5      |
| `11011`   | 4      |
| `10111`   | 4      |
| `00111`   | 4      |
| `00011`   | 4      |
| `01000`   | 3      |
| Other     | 12     |

### Probabilities (Top Results)

| Bitstring | Probability |
|-----------|-------------|
| `00000`   | 43.75%      |
| `11111`   | 44.14%      |

The ideal GHZ state should produce only `00000` and `11111` with 50% each. Our results show **87.89%** in the correct states, with the remaining ~12% due to hardware noise (decoherence, gate errors).

---

## File Overview

| File | Purpose |
|------|---------|
| `save.py` | Reads `.env` and persists IBM Quantum credentials |
| `mini-QAOA.py` | Runs GHZ + QAOA experiments on real hardware |
| `.env` | Stores API token & instance CRN (excluded from VCS) |

---

## Screenshots

![Details](screenshots/details.png)

![circuit](screenshots/circuit.png)

---

## References

- [Qiskit Documentation](https://docs.quantum.ibm.com/)
- [IBM Quantum Platform](https://quantum.cloud.ibm.com/)
- [QAOA Paper (Farhi et al.)](https://arxiv.org/abs/1411.4028)
