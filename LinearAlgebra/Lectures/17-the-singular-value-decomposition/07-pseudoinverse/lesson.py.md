# 17.7 The pseudoinverse

**Question.** What is the best "inverse" of $\begin{bmatrix}1&2\\2&4\end{bmatrix}$, and what is $x^+$ for $b = (5, 5)$?

**You need:** 17.4, 10.6, 7.7. **You get:** one formula for every system.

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
def svd_signed(A):
    """Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive."""
    U, S, Vt = np.linalg.svd(np.array(A, dtype=float), full_matrices=False)
    for j in range(len(S)):
        size = np.abs(U[:, j])
        if U[int(np.argmax(size >= size.max() - 1e-9)), j] < 0:
            U[:, j], Vt[j] = -U[:, j], -Vt[j]
    return U, S, Vt
```

```python
A = np.array([[1, 2], [2, 4]])
b = np.array([5, 5])
U, S, Vt = svd_signed(A)
Ap = (1 / S[0]) * np.outer(Vt[0], U[:, 0])
x = Ap @ b
plt.figure(figsize=(6, 6))
plt.plot([-1, 4], [2, -0.5], color=GRAY, label='all least squares solutions')
plt.plot([-1, 2], [-2, 4], '--', color=BLUE, label='row space')
arrow(x, BLACK, label='x+, the shortest')
plt.axis('equal'); plt.xlim(-1, 4); plt.ylim(-1, 3); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Invert what can be inverted:

$$A^+ = V\Sigma^+U^\mathsf{T}, \qquad \Sigma^+ = \mathrm{diag}(1/\sigma_1, \dots, 1/\sigma_r, 0, \dots) \tag{1}$$

$x^+ = A^+b$ is the **shortest** of all vectors that minimise $|Ax - b|$.

## Compute

```python
print('A+ =\n' + showm(Ap))
print(f'x+ = {show(x, 2)}, A x+ = {show(A @ x, 2)}')
```

```text
A+ =
[ 0.04  0.08 ]
[ 0.08  0.16 ]
x+ = [0.6 1.2], A x+ = [3 6]
```

## Check

```python
check(np.abs(Ap - 0.04 * A).max() < 1e-9, 'A/25')
residual = A @ x - b
check(np.linalg.norm(A.T @ residual) < 1e-9, 'least squares')
check(abs(x @ np.array([2, -1])) < 1e-9, 'in the row space: shortest')
print('shortest least squares solution')
```

```text
shortest least squares solution
```

### Answer

$A^+ = A/25$ and $x^+ = (0.6, 1.2)$.

## Limits

$A^+$ jumps when a singular value passes through zero: in practice small ones are treated as zero on purpose.

## Exercises

1. $A^+$ for invertible $A$?
2. $AA^+$ is which projection?

### Solutions

1. $A^{-1}$.
2. Onto the column space.

## Summary

- The pseudoinverse solves what can be solved, as briefly as possible.
