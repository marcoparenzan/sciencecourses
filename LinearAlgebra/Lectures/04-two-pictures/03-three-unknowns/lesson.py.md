# 4.3 Three unknowns: planes in space

**Question.** Where do the three planes $2x - y = 0$, $-x + 2y - z = -1$ and $-3y + 4z = 4$ meet?

**You need:** 1.6, 4.1, 4.2. **You get:** the two pictures with three unknowns.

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
```

```python
plt.figure(figsize=(7, 6))
ax = space(3, 22, -60)
planes(ax, [(2, -1, 0, 0), (-1, 2, -1, -1), (0, -3, 4, 4)], [BLUE, ORANGE, GREEN], 3)
ax.scatter([0], [0], [1], color=BLACK, s=60)
ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_zlabel('z'); ax.set_title('the row picture: three planes')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

```python
A = np.array([[2, -1, 0], [-1, 2, -1], [0, -3, 4]])
b = np.array([0, -1, 4])

plt.figure(figsize=(7, 6))
ax = space(3.2, 20, -30)
arrow3(ax, A[:, 0], BLUE, label='column x')
arrow3(ax, A[:, 1], ORANGE, label='column y')
arrow3(ax, b, BLACK, label='b', width=6)
arrow3(ax, A[:, 2], GREEN, label='column z')
ax.legend(loc='upper left'); ax.set_title('the column picture')
plt.show()
```

![Figure 2](lesson.py_images/cell-004-1.png)

In the first figure each **equation** is a plane, and two planes cut in a line that pierces the third. In the second each **unknown** owns an arrow, and we look for the weights that build $b$.

## Equations

$$\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-3&4\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix} = \begin{bmatrix}0\\-1\\4\end{bmatrix} \tag{1}$$

$$x\,a_1 + y\,a_2 + z\,a_3 = b \tag{2}$$

Look at $b$: it is the third column (in the figure the green arrow lies on the black one).

## Compute

```python
x = np.linalg.solve(A, b)
print('solution: ' + show(x, 4))
```

```text
solution: [0 0 1]
```

## Check

Each plane contains the point:

```python
for i in range(3):
    print(f'plane {i + 1}: {num(A[i] @ x)} = {b[i]}')
check(np.linalg.norm(A @ x - b) < 1e-12, 'A x = b')
```

```text
plane 1: 0 = 0
plane 2: -1 = -1
plane 3: 4 = 4
```

### Answer

At $(0, 0, 1)$: none of the first two arrows, one of the third.

## Limits

With more than three unknowns there is nothing to draw, but both readings stay: hyperplanes that meet, or $n$ arrows to combine.

## Exercises

1. Which $b$ makes $(1, 1, 1)$ the solution?
2. What do $x = 0$, $y = 0$, $z = 0$ meet in?

### Solutions

1. The sum of the columns, $(1, 0, 1)$.
2. The origin.

## Summary

- Rows: planes and their common point.
- Columns: arrows and the weights that reach $b$.
