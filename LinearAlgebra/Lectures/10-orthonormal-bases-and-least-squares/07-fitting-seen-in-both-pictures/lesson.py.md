# 10.7 Fitting a line, seen in both pictures

**Question.** In the picture of 10.6 the errors are vertical bars. Where is the error in the column picture?

**You need:** 10.6, 4.2. **You get:** regression as a projection in data space.

## The picture

The data are **one arrow** in $\mathbb{R}^4$, and the columns of $A$ are two more. We cannot draw four dimensions; here is the same with three points $(0,1)$, $(1,4)$, $(2,4)$:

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
```

```python
A = np.array([[1, 0], [1, 1], [1, 2]])
y = np.array([1, 4, 4])
c = np.linalg.solve(A.T @ A, A.T @ y)
p = A @ c
plt.figure(figsize=(7, 6))
ax = space(5, 18, -20)
planes(ax, [(1, -2, 1, 0)], [GRAY], 5, alpha=0.35)
arrow3(ax, A[:, 0], BLUE, label='ones'); arrow3(ax, A[:, 1], ORANGE, label='x')
arrow3(ax, y, BLACK, label='data y'); arrow3(ax, p, '#1b9e5a', label='fit p')
ax.plot([p[0], y[0]], [p[1], y[1]], [p[2], y[2]], '--', color=BLACK, linewidth=2)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$y = \underbrace{A\hat x}_{p,\ \text{in } C(A)} + \underbrace{e}_{\perp\, C(A)} \tag{1}$$

The vertical bars of the plot are the **components** of the single arrow $e$. Pythagoras splits the data: $\lVert y\rVert^2 = \lVert p\rVert^2 + \lVert e\rVert^2$.

## Compute

```python
e = y - p
print(f'p = {show(p, 4)}')
print(f'e = {show(e, 4)}')
print('A^T e = ' + show(A.T @ e, 4))
```

```text
p = [1.5 3 4.5]
e = [-0.5 1 -0.5]
A^T e = [0 0]
```

## Check

```python
print(f'{num(y @ y)} = {num(p @ p)} + {num(e @ e)}')
check(np.linalg.norm(A.T @ e) < 1e-10 and abs(y @ y - p @ p - e @ e) < 1e-10, 'right triangle')
```

```text
33 = 31.5 + 1.5
```

### Answer

It is the single arrow $e$ from the fit $p$ to the data $y$, at right angles to the plane of the columns.

## Limits

The statistics of regression reads the same split: explained and unexplained variation (22.2).

## Exercises

1. When is $e = 0$?
2. What is the dimension of the space where $e$ lives, with $n$ points and a line?

### Solutions

1. When the points are on a line.
2. $n - 2$.

## Summary

- Rows: points and vertical errors. Columns: one data arrow and its projection.
