# 24.4 Energy eigenstates and phases

**Question.** Which states do not appear to change?

**You need:** 24.3, 14.1. **You get:** stationary states and beats.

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
def eig_sorted(A):
    """Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive."""
    w, v = np.linalg.eig(np.array(A))
    w, v = np.array(w, dtype=complex), np.array(v, dtype=complex)
    order = sorted(range(len(w)), key=lambda k: (-round(w[k].real, 9), -w[k].imag))
    w, v = w[order], v[:, order]
    for j in range(v.shape[1]):
        size = np.abs(v[:, j])
        lead = v[int(np.argmax(size >= size.max() - 1e-9)), j]
        v[:, j] = v[:, j] * (lead.conjugate() / abs(lead))
    return w, v
```

```python
from scipy.linalg import expm
H = np.array([[2, 1], [1, 2]])
E, V = eig_sorted(H)
E = E.real
t = np.linspace(0, 8, 300)

def P0(start, s):
    return abs((expm(-1j * s * H) @ start)[0]) ** 2

plt.figure(figsize=(8, 4.5))
plt.plot(t, [P0(V[:, 0], s) for s in t], color=BLUE, linewidth=2, label='start in an eigenstate')
plt.plot(t, [P0(np.array([1, 0]), s) for s in t], color=ORANGE, linewidth=2, label='start in |0>')
plt.xlabel('t'); plt.ylabel('probability of 0'); plt.ylim(0, 1.2); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

If $H|E\rangle = E|E\rangle$ then $U(t)|E\rangle = e^{-iEt/\hbar}|E\rangle$: a global phase, **stationary**. In general

$$|\psi(t)\rangle = \sum_k c_k e^{-iE_kt/\hbar}|E_k\rangle \tag{1}$$

and only energy **differences** show: beats at $\omega = (E_1 - E_2)/\hbar$.

## Compute

```python
print(f'energies {show(E, 2)}')
period = 2 * np.pi / (E[0] - E[1])
print(f'beat period {num(period)}')
```

```text
energies [3 1]
beat period 3.1416
```

## Check

```python
check(abs(P0(V[:, 0], 3.3) - 0.5) < 1e-9, 'stationary')
check(abs(P0(np.array([1, 0]), period) - 1) < 1e-9 and P0(np.array([1, 0]), period / 2) < 1e-9, 'back after a period, gone after half')
print('period pi')
```

```text
period pi
```

### Answer

The eigenstates of $H$: they only acquire a phase.

## Limits

With many incommensurate energies the state need not return in any short time.

## Exercises

1. Effect of adding $cI$ to $H$?
2. $\langle H\rangle$ over time?

### Solutions

1. A global phase: none observable.
2. Constant.

## Summary

- Energies give the frequencies; eigenstates stand still.
