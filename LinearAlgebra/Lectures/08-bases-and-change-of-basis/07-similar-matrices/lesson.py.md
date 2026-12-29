# 8.7 Similar matrices: one movement, many tables

**Question.** $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ and $\begin{bmatrix}3&0\\1&1\end{bmatrix}$ look different. Can they be the same movement?

**You need:** 8.5. **You get:** what stays when the basis changes.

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
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
def eigen_text(A):
    """The eigenvalues of a matrix that has real ones, the largest first."""
    values = sorted(np.linalg.eigvals(A).real, reverse=True)
    return '[' + ', '.join(f'{num(v)}+0j' for v in values) + ']'
```

```python
A = np.array([[2, 1], [1, 2]])
M = np.array([[3, 0], [1, 1]])
B = np.array([[2, -1], [1, 1]])

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(A, extent=2); arrow(A[:, 0], BLUE); arrow(A[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-7, 7); plt.ylim(-7, 7); plt.title('first table')
plt.subplot(1, 2, 2); transformed_grid(M, extent=2); arrow(M[:, 0], BLUE); arrow(M[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-7, 7); plt.ylim(-7, 7); plt.title('second table')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$A$ and $M$ are **similar** when $M = B^{-1}AB$ for an invertible $B$: the same map, written in the basis $B$. Similar matrices share

$$\det M = \det A, \qquad \operatorname{tr} M = \operatorname{tr} A \tag{1}$$

where the trace $\operatorname{tr}$ is the sum of the diagonal. They share the rank and the eigenvalues too.

## Compute

```python
similar = np.linalg.inv(B) @ (A @ B)
print(showm(similar))
for name, X in (('A', A), ('M', M)):
    print(f'{name}: trace {num(np.trace(X), 2)}, det {num(np.linalg.det(X), 2)}, eigenvalues {eigen_text(X)}')
```

```text
[ 3  0 ]
[ 1  1 ]
A: trace 4, det 3, eigenvalues [3+0j, 1+0j]
M: trace 4, det 3, eigenvalues [3+0j, 1+0j]
```

## Check

```python
check(np.abs(similar - M).max() < 1e-12, 'M = B^-1 A B')
check(abs(np.trace(A) - np.trace(M)) < 1e-12 and abs(np.linalg.det(A) - np.linalg.det(M)) < 1e-12, 'invariants')
print('similar')
```

```text
similar
```

### Answer

Yes: with $B$ made of $(2,1)$ and $(-1,1)$ the first becomes the second.

## Limits

Equal trace and determinant do not guarantee similarity: $I$ and the shear $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ have both equal, yet $B^{-1}IB = I$ always.

## Exercises

1. Is $2I$ similar to any other matrix?
2. Show that $\det(B^{-1}AB) = \det A$.

### Solutions

1. No: $B^{-1}(2I)B = 2I$.
2. Determinants multiply (11.6), and $\det B^{-1}\det B = 1$.

## Summary

- Similar matrices are one map in different bases.
- Trace, determinant, rank and eigenvalues belong to the map, not to the table.
