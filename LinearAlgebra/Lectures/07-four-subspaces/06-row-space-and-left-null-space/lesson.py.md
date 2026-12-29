# 7.6 Row space and left null space

**Question.** Which combination of the **rows** of $\begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}$ gives zero?

**You need:** 7.2, 3.8. **You get:** the third and fourth subspaces.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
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
def planes(ax, list_of_planes, colors, radius, alpha=0.45):
    """The planes a x + b y + c z = d, as far as they are inside the box."""
    half = np.array([radius * 4 / 3, radius * 4 / 3, radius])
    for (a, b, c, d), color in zip(list_of_planes, colors):
        normal = np.array([a, b, c], dtype=float)
        k = int(np.argmax(np.abs(normal)))             # solve for this variable, mesh the other two
        i, j = (k + 1) % 3, (k + 2) % 3
        u, v = np.linspace(-half[i], half[i], 49), np.linspace(-half[j], half[j], 49)
        for r in range(48):
            for s in range(48):
                corners = []
                for p, q in ((u[r], v[s]), (u[r + 1], v[s]), (u[r + 1], v[s + 1]), (u[r], v[s + 1])):
                    point = [0.0, 0.0, 0.0]
                    point[i], point[j] = p, q
                    point[k] = (d - normal[i] * p - normal[j] * q) / normal[k]
                    corners.append(tuple(point))
                for sign in (1, -1):                   # cut away what is outside the box
                    corners = clip(corners, k, sign, half[k])
                if len(corners) > 2:
                    ax.add_collection3d(Poly3DCollection([corners], facecolor=color, alpha=alpha))
def clip(polygon, axis, sign, limit):
    """The part of a polygon in space where sign * p[axis] <= limit."""
    out = []
    for i in range(len(polygon)):
        p, q = polygon[i], polygon[(i + 1) % len(polygon)]
        inside_p, inside_q = sign * p[axis] <= limit, sign * q[axis] <= limit
        if inside_p:
            out.append(p)
        if inside_p != inside_q:
            t = (limit - sign * p[axis]) / (sign * q[axis] - sign * p[axis])
            out.append(tuple(u + t * (v - u) for u, v in zip(p, q)))
    return out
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
def rref(A):
    """The reduced row echelon form of A and the numbers of its pivot columns."""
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
    R[np.abs(R) < 1e-12] = 0
    return R, pivots
def gram_basis(A):
    """An orthonormal basis of the column space: Gram-Schmidt, applied twice, on the pivot columns."""
    A = np.array(A, dtype=float)
    basis = []
    for j in rref(A)[1]:
        v = A[:, j]
        for again in range(2):
            for q in basis:
                v = v - (q @ v) * q
        basis.append(v / np.linalg.norm(v))
    return np.column_stack(basis)
```

```python
A = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2]])
y = special_solutions(A.T)[:, 0]
plt.figure(figsize=(12, 5))
ax = space(2.2, 30, -70, (1, 2, 1))
planes(ax, [(1, 1, -1, 0)], [GRAY], 2.2, alpha=0.3)
for i in range(3):
    arrow3(ax, A[i], BLUE)
arrow3(ax, special_solutions(A)[:, 0], BLACK)
ax.set_title('input side: rows, and the null space')
ax = space(2.2, 30, -70, (1, 2, 2))
planes(ax, [(1, 1, -1, 0)], [GRAY], 2.2, alpha=0.3)
for j in range(3):
    arrow3(ax, A[:, j], ORANGE)
arrow3(ax, y, BLACK)
ax.set_title('output side: columns, and the left null space')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

| Subspace | Definition | Lives in | Dimension |
|---|---|---|---|
| column space | $C(A)$ | $\mathbb{R}^m$ | $r$ |
| null space | $N(A)$ | $\mathbb{R}^n$ | $n - r$ |
| row space | $C(A^\mathsf{T})$ | $\mathbb{R}^n$ | $r$ |
| left null space | $N(A^\mathsf{T})$ | $\mathbb{R}^m$ | $m - r$ |

"Left" because $y^\mathsf{T}A = 0$. Each $y$ is a recipe of rows that cancels, and a condition on $b$: $y \cdot b = 0$.

## Compute

```python
print('y = ' + show(y, 2))
print('basis of the row space:\n' + showm(gram_basis(A.T)))
```

```text
y = [-1 -1 1]
basis of the row space:
[ 0.7071  -0.4082 ]
[      0   0.8165 ]
[ 0.7071   0.4082 ]
```

## Check

```python
print('y^T A = ' + show(A.T @ y, 2))
check(np.linalg.norm(A.T @ y) < 1e-12, 'left null')
check(np.array_equal(y, [-1, -1, 1]), 'row3 - row1 - row2')
print(f'y.(1,2,3) = {num(y @ [1, 2, 3])}, y.(1,2,4) = {num(y @ [1, 2, 4])}')
```

```text
y^T A = [0 0 0]
y.(1,2,3) = 0, y.(1,2,4) = 1
```

### Answer

Row 3 minus row 1 minus row 2.

## Limits

This matrix is symmetric, so the two sides look alike. For an $m \times n$ matrix they are spaces of different sizes.

## Exercises

1. For a 3×4 matrix of rank 2, give the four dimensions.
2. What does $y\cdot b = 0$ mean for $Ax = b$?

### Solutions

1. $C$: 2, $N$: 2, row space: 2, left null: 1.
2. It is a condition for a solution to exist.

## Summary

- Four subspaces, two on each side.
- The left null space holds the conditions on $b$.
