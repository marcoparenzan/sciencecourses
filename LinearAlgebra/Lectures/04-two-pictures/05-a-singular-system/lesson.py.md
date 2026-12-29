# 4.5 A singular system seen both ways

**Question.** Three planes, no two parallel, and yet no common point. How?

**You need:** 4.3, 4.4. **You get:** what singular looks like by rows and by columns.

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
def rref(A):
    """The reduced row echelon form of A and the numbers of its pivot columns."""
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
    R[np.abs(R) < 1e-12] = 0
    return R, pivots
```

```python
A = np.array([[1, 1, 0], [0, 1, 1], [1, 2, 1]])
three = [(1, 1, 0, 1), (0, 1, 1, 1), (1, 2, 1, -1)]

plt.figure(figsize=(12, 5.5))
ax = space(3, 25, 20, (1, 2, 1))
planes(ax, three, [BLUE, ORANGE, GREEN], 3)
ax.set_title('three planes')
ax = space(3, 35.3, -45, (1, 2, 2))      # looking along (1, -1, 1), the direction of the three lines
planes(ax, three, [BLUE, ORANGE, GREEN], 3, alpha=1)
ax.set_title('seen along the prism: a triangle')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

```python
plt.figure(figsize=(7, 6))
ax = space(2.5, 20, -60)
planes(ax, [(1, 1, -1, 0)], [GRAY], 2.5, alpha=0.3)
arrow3(ax, A[:, 0], BLUE, label='column 1')
arrow3(ax, A[:, 1], ORANGE, label='column 2')
arrow3(ax, A[:, 2], GREEN, label='column 3')
arrow3(ax, [1, 1, -1], BLACK, label='b, off the plane')
ax.legend(loc='upper left'); ax.set_title('the three columns lie in one plane')
plt.show()
```

![Figure 2](lesson.py_images/cell-004-1.png)

The planes cut each other in pairs along three parallel lines. The columns lie in one plane, so their combinations never leave it.

## Equations

Row 3 of $A$ is row 1 plus row 2. So the left sides satisfy the same relation, and a solution can exist only if the right sides do:

$$b_3 = b_1 + b_2 \tag{1}$$

By columns: $a_2 = a_1 + a_3$, and all three columns lie on the plane $z = x + y$. So $b$ is reachable only if $b_3 = b_1 + b_2$, the same condition (1).

## Compute

```python
print(f'rank {np.linalg.matrix_rank(A)}, det {num(np.linalg.det(A))}')
for b in ([1, 1, -1], [1, 1, 2]):
    R, pivots = rref(np.column_stack([A, b]))
    print(f'b = {show(b)}:\n{showm(R)}\n' + ('no solution' if 3 in pivots else 'infinitely many'))
```

```text
rank 2, det 0
b = [1.0000 1.0000 -1.0000]:
[ 1  0  -1  0 ]
[ 0  1   1  0 ]
[ 0  0   0  1 ]
no solution
b = [1.0000 1.0000 2.0000]:
[ 1  0  -1  0 ]
[ 0  1   1  1 ]
[ 0  0   0  0 ]
infinitely many
```

## Check

```python
n = special_solutions(A)[:, 0]
print('A n = 0 for n = ' + show(n))
check(np.linalg.norm(A @ n) < 1e-12, 'null direction')
check(np.array_equal(A[:, 1], A[:, 0] + A[:, 2]), 'a2 = a1 + a3')
```

```text
A n = 0 for n = [1.0000 -1.0000 1.0000]
```

### Answer

One equation's left side is a combination of the others while its right side is not. The planes form a prism.

## Limits

Whether the columns satisfy $z = x + y$ is a property of this matrix. In general the plane of the columns is found as in 7.1.

## Exercises

1. For which $c$ does $b = (2, 3, c)$ have solutions?
2. When it has, how many?

### Solutions

1. $c = 5$.
2. Infinitely many: a line.

## Summary

- Singular by rows: the planes have no single common point.
- Singular by columns: the arrows do not fill space.
- The same condition on $b$ shows in both.
