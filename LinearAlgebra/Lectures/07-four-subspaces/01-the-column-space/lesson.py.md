# 7.1 The column space: what can be reached

**Question.** For $A = \begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}$, which of $(1,2,3)$ and $(1,2,4)$ can be written as $Ax$?

**You need:** 6.3. **You get:** the first of the four subspaces.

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
plt.figure(figsize=(7, 6))
ax = space(3.5, 30, -70)
planes(ax, [(1, 1, -1, 0)], [GRAY], 3.5, alpha=0.35)
arrow3(ax, A[:, 0], BLUE); arrow3(ax, A[:, 1], ORANGE); arrow3(ax, A[:, 2], '#1b9e5a')
arrow3(ax, [1, 2, 3], BLACK, label='(1, 2, 3)')
arrow3(ax, [1, 2, 4], '#8e44ad', label='(1, 2, 4)')
ax.legend(loc='upper left'); ax.set_title('the column space is a plane')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **column space** $C(A)$ is the span of the columns: all the vectors $Ax$. For an $m \times n$ matrix it lives in $\mathbb{R}^m$, and

$$Ax = b \text{ has a solution} \iff b \in C(A) \tag{1}$$

Here the third column is the sum of the first two, so $C(A)$ is the plane $b_3 = b_1 + b_2$.

## Compute

```python
print(f'rank {np.linalg.matrix_rank(A)}')
print('an orthonormal basis of C(A):\n' + showm(gram_basis(A)))

def reachable(b):
    return bool(np.linalg.matrix_rank(np.column_stack([A, b])) == np.linalg.matrix_rank(A))

print(f'(1,2,3): {reachable([1, 2, 3])}, (1,2,4): {reachable([1, 2, 4])}')
```

```text
rank 2
an orthonormal basis of C(A):
[ 0.7071  -0.4082 ]
[      0   0.8165 ]
[ 0.7071   0.4082 ]
(1,2,3): True, (1,2,4): False
```

## Check

```python
print('A (1, 2, 0) = ' + show(A @ [1, 2, 0], 0))
check(reachable([1, 2, 3]) and not reachable([1, 2, 4]), 'membership')
check(np.array_equal(A @ [1, 2, 0], [1, 2, 3]), 'one solution')
```

```text
A (1, 2, 0) = [1 2 3]
```

### Answer

Only $(1,2,3)$, for example as $A(1,2,0)$.

## Limits

Row operations change the column space. Use them to find **which** columns have pivots, then take those columns of the original matrix.

## Exercises

1. What is $C(I)$?
2. What is the column space of the zero matrix?

### Solutions

1. All of $\mathbb{R}^n$.
2. $\{0\}$.

## Summary

- $C(A)$: everything $A$ can produce.
- It decides whether $Ax = b$ is solvable.
