# 2.7 Maps between different dimensions

**Question.** A drawing program shows a 3D cube on a flat screen with the matrix $\begin{bmatrix}1&0&-0.5\\0&1&-0.5\end{bmatrix}$. Where on the screen is the corner $(2, 2, 2)$?

**You need:** 2.1. **You get:** matrices that are not square, and how to read their shape.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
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
```

```python
M = np.array([[1, 0, -0.5], [0, 1, -0.5]])
corners = [np.array([2 * (i & 1), 2 * ((i >> 1) & 1), 2 * ((i >> 2) & 1)]) for i in range(8)]

plt.figure()
for i in range(8):
    for bit in [1, 2, 4]:
        if i & bit == 0:
            p, q = M @ corners[i], M @ corners[i | bit]
            plt.plot([p[0], q[0]], [p[1], q[1]], color=GRAY, linewidth=1)
arrow(M[:, 0], BLUE, 'image of e1')
arrow(M[:, 1], ORANGE, 'image of e2')
arrow(M[:, 2], GREEN, 'image of e3')
c = M @ [2, 2, 2]
plt.plot([c[0]], [c[1]], 'o', color=BLACK, markersize=9, label='corner (2, 2, 2)')
plt.axis('equal'); plt.xlim(-2, 3.5); plt.ylim(-1.5, 3); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A matrix with $m$ rows and $n$ columns takes vectors with $n$ components to vectors with $m$:

$$A : \mathbb{R}^n \to \mathbb{R}^m, \qquad A \text{ is } m \times n \tag{1}$$

The reading of 2.1 does not change: **the columns are where the $n$ basis arrows land**, and there are $n$ of them, each in $\mathbb{R}^m$.

From 3D to 2D something must be lost: some non-zero direction is sent to zero. From 2D to 3D, the image is at most a plane.

## Compute

```python
hidden = special_solutions(M)[:, 0]
print('corner: ' + show(c))
print('direction sent to zero:\n' + showm(hidden.reshape(-1, 1)))
```

```text
corner: [1.0000 1.0000]
direction sent to zero:
[ 0.5 ]
[ 0.5 ]
[   1 ]
```

A $3 \times 2$ matrix lays the plane into space:

```python
L = np.array([[1, 0], [0, 1], [1, 1]])
plt.figure(figsize=(7, 6))
ax = space(3, 25, 25)
planes(ax, [[1, 1, -1, 0]], [GRAY], 3, alpha=0.25)
for k in range(-2, 3):
    a, b = L @ [k, -1.5], L @ [k, 1.5]
    ax.plot([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], color=GRAY, linewidth=0.8)
    e, f = L @ [-1.5, k], L @ [1.5, k]
    ax.plot([e[0], f[0]], [e[1], f[1]], [e[2], f[2]], color=GRAY, linewidth=0.8)
arrow3(ax, L[:, 0], BLUE); arrow3(ax, L[:, 1], ORANGE)
ax.set_title('the plane, placed in space')
plt.show()
```

![Figure 2](lesson.py_images/cell-007-1.png)

## Check

The hidden direction explains why points coincide on the screen:

```python
moved = np.array([2, 2, 2]) + 1.5 * hidden
print(f'{show(moved, 2)} is drawn at {show(M @ moved, 2)}')
check(np.allclose(M @ moved, c), 'same place on the screen')
```

```text
[2.75 2.75 3.5] is drawn at [1 1]
```

### Answer

At $(1, 1)$.

## Limits

This oblique drawing is linear. A camera with perspective is not: far things shrink, which no single matrix on $(x, y, z)$ does (2.9 gives the trick).

## Exercises

1. What shape has a matrix from $\mathbb{R}^5$ to $\mathbb{R}^2$?
2. Which vector does $[1\;1\;1]$ send to zero, for instance?

### Solutions

1. $2 \times 5$.
2. $(1, -1, 0)$.

## Summary

- Shape $m \times n$: from $n$ dimensions to $m$.
- The columns are the images of the basis arrows.
- Going down in dimension loses directions; going up cannot fill the space.
