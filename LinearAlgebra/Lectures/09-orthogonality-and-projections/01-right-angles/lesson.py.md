# 9.1 Right angles between vectors and between subspaces

**Question.** Are the floor and a wall of a room orthogonal subspaces?

**You need:** 1.5, 6.2. **You get:** what it means for whole spaces to be perpendicular.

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
plt.figure(figsize=(7, 6))
ax = space(2, 25, -50)
planes(ax, [(0, 0, 1, 0), (1, 0, 0, 0)], [BLUE, ORANGE], 2)
arrow3(ax, [0, 1.5, 0], BLACK, label='in both')
ax.legend(loc='upper left'); ax.set_title('floor and wall share a line')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Two vectors are **orthogonal** when $u \cdot v = 0$. Two subspaces $S$ and $T$ are orthogonal when

$$s \cdot t = 0 \quad \text{for every } s \in S,\ t \in T \tag{1}$$

A vector in both would have $s \cdot s = 0$, so **orthogonal subspaces meet only in 0**. It is enough to test (1) on the basis vectors.

## Compute

```python
floor = np.column_stack([[1, 0, 0], [0, 1, 0]])
wall = np.column_stack([[0, 1, 0], [0, 0, 1]])
print('dot products of the basis vectors:\n' + showm(floor.T @ wall))
print(f'(1,2,2).(2,1,-2) = {np.dot([1, 2, 2], [2, 1, -2])}')
```

```text
dot products of the basis vectors:
[ 0  0 ]
[ 1  0 ]
(1,2,2).(2,1,-2) = 0
```

## Check

```python
check(np.dot([0, 1, 0], [0, 1, 0]) != 0 and np.any(floor.T @ wall != 0), 'not orthogonal')
print('floor and wall are not orthogonal subspaces')
```

```text
floor and wall are not orthogonal subspaces
```

### Answer

No. They meet at right angles as surfaces, but share a line, and a vector of that line is not orthogonal to itself.

## Limits

Orthogonal subspaces of space have dimensions adding to at most 3: a plane and a line can be, two planes cannot.

## Exercises

1. Which line is orthogonal to the floor?
2. Is $\{0\}$ orthogonal to every subspace?

### Solutions

1. The $z$ axis.
2. Yes.

## Summary

- Orthogonal subspaces: every vector of one is at right angles to every vector of the other.
- They intersect only in 0.
