# 10.8 Fitting curves and planes

**Question.** Can least squares, which is linear, fit a parabola?

**You need:** 10.6. **You get:** linear in the unknowns, not in the data.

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
def sci(x):
    """A number as 1.23E-4, with at most two decimals."""
    mantissa, exponent = f'{x:.2E}'.split('E')
    return f"{mantissa.rstrip('0').rstrip('.')}E{int(exponent):+d}"
```

```python
x, y = np.array([0, 1, 2, 3]), np.array([1, 3, 4, 4])
A = np.column_stack([np.ones(4), x, x**2])
c = np.linalg.solve(A.T @ A, A.T @ y)
plt.figure()
t = np.linspace(-0.5, 3.5)
plt.plot(t, c[0] + c[1] * t + c[2] * t * t, color=BLUE, linewidth=2, label='parabola')
plt.plot(x, y, 'o', color=BLACK, markersize=8)
plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

```python
px, py, z = np.array([0, 1, 0, 1]), np.array([0, 0, 1, 1]), np.array([1, 3, 2, 5])
B = np.column_stack([np.ones(4), px, py])
w = np.linalg.solve(B.T @ B, B.T @ z)
plt.figure(figsize=(7, 6))
ax = space(5, 22, -100)
planes(ax, [(w[1], w[2], -1, -w[0])], [GRAY], 5, alpha=0.35)
for i in range(4):
    ax.scatter([px[i]], [py[i]], [z[i]], color=BLACK, s=40)
    ax.plot([px[i], px[i]], [py[i], py[i]], [z[i], w[0] + w[1] * px[i] + w[2] * py[i]], color=ORANGE, linewidth=2)
ax.set_title('best plane through four points')
plt.show()
```

![Figure 2](lesson.py_images/cell-004-1.png)

## Equations

The model only needs to be linear in the **unknowns**:

$$y = c_0 + c_1 x + c_2 x^2, \qquad z = w_0 + w_1 x + w_2 y \tag{1}$$

The columns of $A$ are the functions $1, x, x^2$ sampled at the data.

## Compute

```python
print('parabola: ' + show(c, 4))
print('plane:    ' + show(w, 4))
```

```text
parabola: [1 2.5 -0.5]
plane:    [0.75 2.5 1.5]
```

## Check

```python
r = y - A @ c
print(f'parabola residual {sci(np.linalg.norm(r))}')
check(np.linalg.norm(c - [1, 2.5, -0.5]) < 1e-10 and np.linalg.norm(r) < 1e-10, 'exact parabola')
check(np.linalg.norm(w - [0.75, 2.5, 1.5]) < 1e-10, 'plane')
```

```text
parabola residual 2.64E-15
```

### Answer

Yes: $y = 1 + 2.5x - 0.5x^2$, which here passes through all four points.

## Limits

A model with the unknown in an exponent, $y = e^{kx}$, is not linear in $k$. A polynomial of high degree fits everything and predicts nothing (22.4).

## Exercises

1. How would you fit $y = a\sin x + b\cos x$?
2. Which degree interpolates four points?

### Solutions

1. Columns $\sin x_i$ and $\cos x_i$.
2. Three.

## Summary

- Any linear combination of chosen functions can be fitted.
