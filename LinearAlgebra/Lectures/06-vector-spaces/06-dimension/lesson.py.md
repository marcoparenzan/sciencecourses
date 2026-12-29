# 6.6 Dimension

**Question.** What is the dimension of the plane $x + y + z = 0$?

**You need:** 6.5. **You get:** the one number that measures the size of a space.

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
plt.figure(figsize=(7, 6))
ax = space(2, 22, 20)
planes(ax, [(1, 1, 1, 0)], [GRAY], 2, alpha=0.35)
arrow3(ax, [-1, 1, 0], BLUE, label='basis 1'); arrow3(ax, [-1, 0, 1], ORANGE)
arrow3(ax, [1, -1, 0], '#1b9e5a', label='basis 2'); arrow3(ax, [1, 1, -2], BLACK)
ax.legend(loc='upper left'); ax.set_title('two bases of the same plane, two arrows each')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**All bases of a space have the same number of elements.** That number is the **dimension**. In a space of dimension $d$:

- more than $d$ vectors are dependent;
- fewer than $d$ cannot span;
- $d$ independent vectors are automatically a basis.

## Compute

The plane is the null space of the $1\times3$ matrix $[1\;1\;1]$:

```python
basis = special_solutions([[1, 1, 1]])
print(showm(basis))
print(f'dimension {basis.shape[1]}')
```

```text
[ -1  -1 ]
[  1   0 ]
[  0   1 ]
dimension 2
```

## Check

A second basis must be expressible with the first, and the two together still have rank 2:

```python
both = np.column_stack([basis[:, 0], basis[:, 1], [1, -1, 0], [1, 1, -2]])
print(f'rank of the four vectors: {np.linalg.matrix_rank(both)}')
check(basis.shape[1] == 2 and np.linalg.matrix_rank(both) == 2, 'dimension 2')
```

```text
rank of the four vectors: 2
```

### Answer

2: a plane needs two numbers to say where we are.

## Limits

Some spaces need infinitely many basis elements, such as all polynomials. Part 19 and part 24 touch them.

## Exercises

1. What is the dimension of $\{0\}$?
2. Of the solutions of $x + y + z + w = 0$?

### Solutions

1. 0: the empty basis.
2. 3.

## Summary

- Dimension: the number of elements of any basis.
- It counts the independent directions.
