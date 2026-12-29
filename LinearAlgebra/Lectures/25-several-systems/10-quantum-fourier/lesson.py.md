# 25.10 The quantum Fourier transform

**Question.** How does a state with period 4 among 16 look after a Fourier transform?

**You need:** 19.4, 25.7. **You get:** period finding, the heart of Shor's algorithm.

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
def stems(x, y, color=BLUE):
    """A vertical line with a dot on top for each sample."""
    for a, b in zip(x, y):
        plt.plot([a, a], [0, b], color=color)
    plt.plot(x, y, 'o', color=color)
```

```python
N = 16
state = np.array([1 if k % 4 == 1 else 0 for k in range(N)], dtype=complex)
state = state / np.linalg.norm(state)
F = np.fft.fft(np.eye(N)).conj().T / np.sqrt(N)
out = F @ state
plt.figure(figsize=(9, 5))
plt.subplot(2, 1, 1); stems(np.arange(N), np.abs(state) ** 2, BLUE); plt.title('before: period 4, starting at 1')
plt.subplot(2, 1, 2); stems(np.arange(N), np.abs(out) ** 2, ORANGE); plt.title('after: multiples of 16/4')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\mathrm{QFT}\,|j\rangle = \frac1{\sqrt N}\sum_k e^{2\pi ijk/N}|k\rangle \tag{1}$$

A shift of the input only changes phases, so the output probabilities show the **period**: peaks at multiples of $N/r$. On $n$ qubits it takes about $n^2/2$ gates.

## Compute

```python
found = [k for k in range(N) if abs(out[k]) > 1e-9]
for k in found:
    print(f'outcome {k}: probability {num(abs(out[k]) ** 2, 2)}')
H = np.sqrt(0.5) * np.array([[1, 1], [1, -1]])
one = np.eye(2)
controlled = np.diag([1, 1, 1, 1j])
swap = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
circuit = swap @ np.kron(one, H) @ controlled @ np.kron(H, one)
```

```text
outcome 0: probability 0.25
outcome 4: probability 0.25
outcome 8: probability 0.25
outcome 12: probability 0.25
```

## Check

```python
check(found == [0, 4, 8, 12], 'multiples of 4')
check(np.abs(circuit - 0.5 * np.fft.fft(np.eye(4)).conj().T).max() < 1e-12, 'two qubits: H, controlled phase, H, swap')
print('the period shows')
```

```text
the period shows
```

### Answer

Probability $\tfrac14$ on each of 0, 4, 8, 12, and nothing elsewhere.

## Limits

The amplitudes cannot be read out: one measurement gives one peak, and the period is inferred from a few.

## Exercises

1. Output for a constant state?
2. Peaks for period 2?

### Solutions

1. Only $|0\rangle$.
2. 0 and 8.

## Summary

- The QFT is the DFT matrix, built from few gates.
