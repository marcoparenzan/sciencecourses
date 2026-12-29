# 7.8 Rank one: the building block

**Question.** $\begin{bmatrix}2&1&3\\4&2&6\end{bmatrix}$ has six entries. How many numbers does it really need?

**You need:** 3.3, 7.5. **You get:** matrices made of one column and one row.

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
def space(radius=3, elevation=22, azimuth=-60, cell=(1, 1, 1)):
    """3-D axes: a box of half side radius, seen from this direction."""
    ax = plt.subplot(*cell, projection='3d')
    ax.set_xlim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_ylim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_zlim(-radius, radius)
    ax.view_init(elevation, azimuth)
    return ax
def arrow3(ax, v, color=BLUE, label=None, width=2):
    ax.quiver(0, 0, 0, v[0], v[1], v[2], color=color, label=label, linewidth=width)
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
```

```python
A = np.array([[2, 1, 3], [4, 2, 6]])
plt.figure(figsize=(7, 6))
ax = space(4, 20, -50)
row = np.array([2, 1, 3])
ax.plot([-1.3 * row[0], 1.3 * row[0]], [-1.3 * row[1], 1.3 * row[1]], [-1.3 * row[2], 1.3 * row[2]], color=GRAY, linewidth=1, label='row space: a line')
arrow3(ax, A[0], BLUE, label='row 1'); arrow3(ax, A[1] * 0.999, ORANGE, label='row 2', width=1)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A matrix of rank 1 is an outer product:

$$A = u v^\mathsf{T}, \qquad A x = u\,(v \cdot x) \tag{1}$$

It reads how much of $v$ is in $x$ and returns that much of $u$. It needs $m + n$ numbers instead of $mn$. A matrix of rank $r$ is a sum of $r$ such pieces.

## Compute

```python
u, v = np.array([1, 2]), np.array([2, 1, 3])
product = np.outer(u, v)
print(showm(product))
x = np.array([1, 1, 1])
print(f'A x = {show(A @ x, 0)}, u (v.x) = {show(u * (v @ x), 0)}')
print('flattened directions:\n' + showm(special_solutions(A)))
```

```text
[ 2  1  3 ]
[ 4  2  6 ]
A x = [6 12], u (v.x) = [6 12]
flattened directions:
[ -0.5  -1.5 ]
[    1     0 ]
[    0     1 ]
```

## Check

```python
check(np.array_equal(product, A), 'A = u v^T')
check(np.linalg.matrix_rank(A) == 1 and special_solutions(A).shape[1] == 2, 'rank 1, null space a plane')
check(np.array_equal(A @ x, u * (v @ x)), 'formula (1)')
```

### Answer

Four are enough: $u = (1,2)$ and $v = (2,1,3)$ have five numbers, one of which is a free scale.

## Limits

The pieces of a given matrix are not unique. The singular value decomposition picks the best ones (17.5).

## Exercises

1. What is $(uv^\mathsf{T})^2$?
2. How many numbers for a 1000×1000 matrix of rank 10 stored as pieces?

### Solutions

1. $(v\cdot u)\,uv^\mathsf{T}$.
2. 20000 instead of a million.

## Summary

- Rank one: one column times one row.
- Every matrix is a sum of as many of these as its rank.
