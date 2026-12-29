# 9.4 Projection onto a plane and onto a subspace

**Question.** Which point of the plane spanned by $(1,0,1)$ and $(0,1,1)$ is closest to $b = (1,2,6)$?

**You need:** 9.3, 3.8. **You get:** the normal equations.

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
```

```python
A = np.array([[1, 0], [0, 1], [1, 1]])
b = np.array([1, 2, 6])
AtA = A.T @ A
xhat = np.linalg.solve(AtA, A.T @ b)
p = A @ xhat
plt.figure(figsize=(7, 6))
ax = space(5.5, 30, -70)
planes(ax, [(1, 1, -1, 0)], [GRAY], 5.5, alpha=0.35)
arrow3(ax, A[:, 0], BLUE); arrow3(ax, A[:, 1], ORANGE)
arrow3(ax, b, BLACK, label='b'); arrow3(ax, p, '#1b9e5a', label='p')
ax.plot([p[0], b[0]], [p[1], b[1]], [p[2], b[2]], '--', color=BLACK, linewidth=1.5)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The point of $C(A)$ is $p = A\hat x$. The error must be at right angles to **every** column: $A^\mathsf{T}(b - A\hat x) = 0$. These are the **normal equations**:

$$A^\mathsf{T}A\,\hat x = A^\mathsf{T}b \tag{1}$$

With independent columns, $A^\mathsf{T}A$ is invertible and $P = A(A^\mathsf{T}A)^{-1}A^\mathsf{T}$.

## Compute

```python
print('A^T A =\n' + showm(AtA))
print(f'x = {show(xhat, 2)}, p = {show(p, 2)}')
e = b - p
print(f'e = {show(e, 2)}')
```

```text
A^T A =
[ 2  1 ]
[ 1  2 ]
x = [2 3], p = [2 3 5]
e = [-1 -1 1]
```

## Check

```python
print('A^T e = ' + show(A.T @ e, 2))
check(np.linalg.norm(A.T @ e) < 1e-12, 'perpendicular')
check(np.linalg.norm(p - [2, 3, 5]) < 1e-12, '(2, 3, 5)')
```

```text
A^T e = [0 0]
```

### Answer

$p = (2,3,5)$, that is $2a_1 + 3a_2$.

## Limits

$A$ is not square, so $A^{-1}$ does not exist and (1) cannot be simplified. Forming $A^\mathsf{T}A$ loses accuracy (20.4).

## Exercises

1. What is $P$ when $A$ is square and invertible?
2. When is $\hat x$ not unique?

### Solutions

1. $I$.
2. When the columns are dependent.

## Summary

- Error ⊥ column space.
- $A^\mathsf{T}A\hat x = A^\mathsf{T}b$.
