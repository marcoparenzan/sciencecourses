# 23.6 Observables are Hermitian matrices

**Question.** Which values can the quantity $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ show, and with what probabilities for $|0\rangle$?

**You need:** 18.3, 16.2. **You get:** the third rule.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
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
A = np.array([[2, 1], [1, 2]])
w, Q = eig_sorted(A)
w, Q = w.real, Q.real
plt.figure(figsize=(6, 6))
arrow((1, 0), BLACK, label='state |0>')
arrow(Q[:, 0], BLUE, label='eigenvector, value 3'); arrow(Q[:, 1], ORANGE, label='eigenvector, value 1')
circle(); plt.axis('equal'); plt.xlim(-1.3, 1.5); plt.ylim(-1.3, 1.3); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Rule 3.** A measurable quantity is a Hermitian matrix $A = \sum_k a_k P_k$. A measurement returns one eigenvalue $a_k$, with probability

$$p_k = \langle\psi|P_k|\psi\rangle \tag{1}$$

and leaves the state in that eigenspace. Hermitian is what makes the values real and the outcomes orthogonal.

## Compute

```python
psi = np.array([1, 0])
values, V = eig_sorted(A)
values = values.real
p = np.array([abs(np.vdot(V[:, k], psi)) ** 2 for k in range(2)])
print(f'values {show(values, 2)}, probabilities {show(p, 2)}')
```

```text
values [3 1], probabilities [0.5 0.5]
```

## Check

```python
check(abs(values[0] - 3) < 1e-9 and abs(values[1] - 1) < 1e-9, '3 and 1')
check(abs(p[0] - 0.5) < 1e-9 and abs(p[0] + p[1] - 1) < 1e-9, 'half each')
print('3 or 1')
```

```text
3 or 1
```

### Answer

3 or 1, each with probability $\tfrac12$.

## Limits

The matrix entries themselves are never measured; only eigenvalues come out.

## Exercises

1. Values of $Z$?
2. Outcome of measuring $I$?

### Solutions

1. $\pm1$.
2. Always 1; nothing is learnt and nothing changes.

## Summary

- Observable: Hermitian. Results: eigenvalues. Aftermath: eigenvector.
