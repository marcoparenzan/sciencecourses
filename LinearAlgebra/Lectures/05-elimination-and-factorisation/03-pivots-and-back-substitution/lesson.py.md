# 5.3 Pivots and back substitution

**Question.** Solve $x + 2y + z = 2$, $3x + 8y + z = 12$, $4y + z = 2$ by hand, in a way a computer can follow.

**You need:** 5.2. **You get:** the algorithm that solves linear systems.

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
```

```python
A = np.array([[1, 2, 1], [3, 8, 1], [0, 4, 1]])
b = np.array([2, 12, 2])
colours = [BLUE, ORANGE, '#1b9e5a']

plt.figure(figsize=(12, 5))
ax = space(4, 25, -55, (1, 2, 1)); planes(ax, [(1, 2, 1, 2), (3, 8, 1, 12), (0, 4, 1, 2)], colours, 4); ax.scatter([2], [1], [-2], color=BLACK, s=60); ax.set_title('the system')
ax = space(4, 25, -55, (1, 2, 2)); planes(ax, [(1, 2, 1, 2), (0, 2, -2, 6), (0, 0, 5, -10)], colours, 4); ax.scatter([2], [1], [-2], color=BLACK, s=60); ax.set_title('after elimination')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The planes changed, the point did not.

## Equations

Work column by column. The entry we divide by is the **pivot**:

$$\left[\begin{array}{ccc|c}\mathbf{1}&2&1&2\\3&8&1&12\\0&4&1&2\end{array}\right] \to \left[\begin{array}{ccc|c}1&2&1&2\\0&\mathbf{2}&-2&6\\0&0&\mathbf{5}&-10\end{array}\right] \tag{1}$$

Then **back substitution**, from the last row up: $z = -2$, then $y$, then $x$.

## Compute

```python
def eliminate(a, rhs):
    n = len(rhs)
    u, c = np.array(a, dtype=float), np.array(rhs, dtype=float)
    for k in range(n):
        print(f'pivot {k + 1}: {num(u[k, k])}')
        for i in range(k + 1, n):
            m = u[i, k] / u[k, k]
            u[i, k:] = u[i, k:] - m * u[k, k:]
            c[i] -= m * c[k]
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        s = c[i]
        for j in range(i + 1, n):
            s -= u[i, j] * x[j]
        x[i] = s / u[i, i]
    return x

solution = eliminate(A, b)
print('solution: ' + show(solution, 4))
```

```text
pivot 1: 1
pivot 2: 2
pivot 3: 5
solution: [2 1 -2]
```

## Check

```python
print('A x = ' + show(A @ solution, 4))
check(np.linalg.norm(solution - [2, 1, -2]) < 1e-12, '(2, 1, -2)')
```

```text
A x = [2 12 2]
```

### Answer

$x = 2$, $y = 1$, $z = -2$. The pivots are 1, 2 and 5.

## Limits

The algorithm above divides by `u[k, k]`: it fails when a pivot is zero (5.4) and loses accuracy when one is tiny (20.3).

## Exercises

1. What is the product of the pivots?
2. Which row operations appear for a triangular $A$?

### Solutions

1. 10, the determinant (11.4).
2. None below the diagonal: go straight to back substitution.

## Summary

- Forward: make the matrix triangular, one pivot per column.
- Backward: solve from the last unknown.
