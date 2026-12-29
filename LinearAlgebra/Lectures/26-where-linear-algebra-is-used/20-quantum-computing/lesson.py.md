# 26.20 Quantum computing

**Question.** Which two gates create two entangled qubits from 00?

**You need:** 18.4, 18.7, 18.9.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| State of n qubits | vector of 2ⁿ complex amplitudes | unit vectors (18.1) |
| Gates | unitary matrices | composition (18.4) |
| Measurement | projectors | squared amplitudes (18.6) |
| Quantum algorithms | Fourier matrix | quantum Fourier transform (19.4) |

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
```

```python
s = np.sqrt(0.5)
H = np.array([[s, s], [s, -s]])
first = np.zeros((4, 4))                      # H on the first qubit, nothing on the second
for i in range(4):
    for j in range(4):
        first[i, j] = H[i // 2, j // 2] if i % 2 == j % 2 else 0
cnot = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
state = cnot @ (first @ np.array([1, 0, 0, 0]))
plt.figure(figsize=(7, 4))
plt.bar([0, 1, 2, 3], state * state, color=BLUE)
plt.xlabel('outcome: 00, 01, 10, 11'); plt.ylabel('probability'); plt.ylim(0, 1)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A Hadamard on the first qubit, then a controlled NOT:

$$|00\rangle \;\to\; \tfrac{1}{\sqrt2}\big(|00\rangle + |10\rangle\big) \;\to\; \tfrac1{\sqrt2}\big(|00\rangle + |11\rangle\big) \tag{1}$$

The result is not a product of one state per qubit: the two are **entangled**.

## Compute

```python
amplitudes = state.reshape(2, 2)
singular = np.linalg.svd(amplitudes)[1]
print(f'amplitudes {show(state, 4)}')
print(f'singular values of the 2x2 table: {show(singular, 4)}')
```

```text
amplitudes [0.7071 0 0 0.7071]
singular values of the 2x2 table: [0.7071 0.7071]
```

## Check

```python
check(abs(state[0] - s) < 1e-12 and abs(state[3] - s) < 1e-12 and state[1] == 0 and state[2] == 0, 'Bell state')
check(np.sum(singular > 1e-9) == 2, 'two singular values: entangled')
print('entangled')
```

```text
entangled
```

### Answer

A Hadamard gate followed by a controlled NOT.

## Limits

A simulation like this needs memory that doubles with each qubit.
