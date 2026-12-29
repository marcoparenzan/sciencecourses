# 16.2 The spectral theorem

**Question.** Can $\begin{bmatrix}3&1\\1&3\end{bmatrix}$ be written as a sum of two projections with weights?

**You need:** 16.1, 9.3. **You get:** $A = Q\Lambda Q^\mathsf{T}$.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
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
A = np.array([[3, 1], [1, 3]])
w, Q = eig_sorted(A)
w, Q = w.real, Q.real
x = np.array([2, 0.5])
p1 = (Q[:, 0] @ x) * Q[:, 0]
p2 = (Q[:, 1] @ x) * Q[:, 1]
plt.figure(figsize=(6, 6))
arrow(x, BLACK, label='x'); arrow(p1, BLUE, label='part along q1'); arrow(p2, ORANGE, label='part along q2')
arrow(A @ x, '#1b9e5a', label='A x = 4 first + 2 second')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Every real symmetric matrix has an orthonormal basis of eigenvectors, even with repeated eigenvalues:

$$A = Q\Lambda Q^\mathsf{T} = \sum_k \lambda_k q_k q_k^\mathsf{T} \tag{1}$$

Each $q_kq_k^\mathsf{T}$ projects onto one axis: split, stretch, add.

## Compute

```python
P1 = np.outer(Q[:, 0], Q[:, 0])
P2 = np.outer(Q[:, 1], Q[:, 1])
print(f'eigenvalues {show(w, 2)}')
print('P1 =\n' + showm(P1) + '\nP2 =\n' + showm(P2))
```

```text
eigenvalues [4 2]
P1 =
[ 0.5  0.5 ]
[ 0.5  0.5 ]
P2 =
[  0.5  -0.5 ]
[ -0.5   0.5 ]
```

## Check

```python
check(np.abs(w[0] * P1 + w[1] * P2 - A).max() < 1e-9, 'A = 4 P1 + 2 P2')
check(np.abs(P1 + P2 - np.eye(2)).max() < 1e-9, 'P1 + P2 = I')
print('spectral decomposition')
```

```text
spectral decomposition
```

### Answer

$A = 4P_1 + 2P_2$, with $P_1, P_2$ the projections onto $(1,1)$ and $(1,-1)$.

## Limits

With repeated eigenvalues the axes can be chosen freely; the projection onto the whole eigenspace is unique.

## Exercises

1. $A^2$ from (1)?
2. $P_1P_2$?

### Solutions

1. $16P_1 + 4P_2$.
2. 0.

## Summary

- A symmetric matrix is a weighted sum of perpendicular projections.
