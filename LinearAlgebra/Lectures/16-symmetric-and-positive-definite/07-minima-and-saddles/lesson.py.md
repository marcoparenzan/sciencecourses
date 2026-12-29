# 16.7 Minima, maxima, saddles

**Question.** What is the origin for $f = x^2 + 4xy + y^2$?

**You need:** 16.5. **You get:** the second-derivative test in many variables.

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
plt.figure(figsize=(12, 4.5))
shapes = [('minimum', lambda x, y: (x * x + y * y) / 3 - 1), ('maximum', lambda x, y: 1 - (x * x + y * y) / 3),
          ('saddle', lambda x, y: (x * x + 4 * x * y + y * y) / 9)]
for k, (name, f) in enumerate(shapes):
    ax = space(2, 22, -88 if k == 2 else -50, (1, 3, k + 1))
    surface(ax, f, 2, 2, cells=30)
    ax.set_title(name)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Near a point where the gradient vanishes,

$$f(x_0 + h) \approx f(x_0) + \tfrac12 h^\mathsf{T}Hh, \qquad H_{ij} = \frac{\partial^2 f}{\partial x_i\partial x_j} \tag{1}$$

$H$ positive definite: minimum. Negative definite: maximum. Mixed signs: saddle.

## Compute

```python
H = np.array([[2, 4], [4, 2]])
values = eig_sorted(H)[0].real
print(f'eigenvalues of H: {show(values, 2)}')

def F(x, y):
    return x * x + 4 * x * y + y * y

print(f'f(1,1) = {F(1, 1)}, f(1,-1) = {F(1, -1)}')
```

```text
eigenvalues of H: [6 -2]
f(1,1) = 6, f(1,-1) = -2
```

## Check

```python
check(values[0] > 0 and values[1] < 0, 'mixed signs')
check(F(0.01, 0.01) > 0 and F(0.01, -0.01) < 0, 'up one way, down the other')
print('a saddle')
```

```text
a saddle
```

### Answer

A saddle, although both pure second derivatives are positive.

## Limits

With a zero eigenvalue the test decides nothing.

## Exercises

1. Classify $x^2 + xy + y^2$.
2. And $-x^2 - 3y^2$.

### Solutions

1. Minimum.
2. Maximum.

## Summary

- The signs of the eigenvalues of the Hessian give the shape.
