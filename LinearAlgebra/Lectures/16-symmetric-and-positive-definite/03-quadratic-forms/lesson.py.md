# 16.3 Quadratic forms

**Question.** What shape is $z = 2x^2 + 2xy + 2y^2$?

**You need:** 16.2. **You get:** $x^\mathsf{T}Ax$ and its surface.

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
def space(radius=3, elevation=22, azimuth=-60, cell=(1, 1, 1)):
    """3-D axes: a box of half side radius, seen from this direction."""
    ax = plt.subplot(*cell, projection='3d')
    ax.set_xlim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_ylim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_zlim(-radius, radius)
    ax.view_init(elevation, azimuth)
    return ax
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
def surface(ax, f, extent, top, cells=40, color=BLUE, alpha=0.85):
    """The surface z = f(x, y) over a square of half side extent, darker where it is lower, cut at -top and top."""
    paint = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    at = [-extent + 2 * extent * i / cells for i in range(cells + 1)]
    corners = [[(x, y, f(x, y)) for y in at] for x in at]
    polygons, colors = [], []
    for i in range(cells):
        for j in range(cells):
            polygon = [corners[i][j], corners[i + 1][j], corners[i + 1][j + 1], corners[i][j + 1]]
            for sign in (1, -1):
                polygon = clip(polygon, 2, sign, top)
            if len(polygon) < 3:
                continue
            light = min(max(0.5 + sum(p[2] for p in polygon) / len(polygon) / (2 * top), 0), 1)
            polygons.append(polygon)
            colors.append(tuple(int(c * (1 - light) * 0.9 + c * light + (255 - c) * light * 0.6) / 255 for c in paint))
    ax.add_collection3d(Poly3DCollection(polygons, facecolors=colors, edgecolor=GRAY, linewidth=0.2, alpha=alpha))
```

```python
plt.figure(figsize=(7, 6))
ax = space(4, 25, -50)
surface(ax, lambda x, y: (2 * x * x + 2 * x * y + 2 * y * y) / 5 - 2, 3, 4)
ax.set_title('the bowl, lowered and scaled by 1/5')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x^\mathsf{T}Ax = \sum_{ij} a_{ij}x_ix_j, \qquad A = \begin{bmatrix}2&1\\1&2\end{bmatrix} \tag{1}$$

Only the symmetric part counts. In eigen-coordinates $y = Q^\mathsf{T}x$ the cross terms vanish:

$$x^\mathsf{T}Ax = \sum_k \lambda_k y_k^2 \tag{2}$$

Here $3y_1^2 + y_2^2$: a bowl, steeper along $(1,1)$.

## Compute

```python
A = np.array([[2, 1], [1, 2]])
w, Q = eig_sorted(A)
w, Q = w.real, Q.real
p = np.array([0.7, -0.4])
y = Q.T @ p
print(f'x^T A x = {num(p @ A @ p)}')
print(f'sum of lambda y^2 = {num(w[0] * y[0] * y[0] + w[1] * y[1] * y[1])}')
```

```text
x^T A x = 0.74
sum of lambda y^2 = 0.74
```

## Check

```python
check(abs(p @ A @ p - (w[0] * y[0] * y[0] + w[1] * y[1] * y[1])) < 1e-9, 'same value')
check(abs(w[0] - 3) < 1e-9 and abs(w[1] - 1) < 1e-9, '3 and 1')
print('a bowl')
```

```text
a bowl
```

### Answer

A bowl with its bottom at the origin, curving 3 along $(1,1)$ and 1 along $(1,-1)$.

## Limits

Forms see only second-degree terms: no tilt, no shift.

## Exercises

1. The symmetric matrix of $x^2 + 4xy$?
2. Shape of $x^2 - y^2$?

### Solutions

1. $\begin{bmatrix}1&2\\2&0\end{bmatrix}$.
2. A saddle.

## Summary

- A quadratic form is a sum of squares along the eigen-axes.
