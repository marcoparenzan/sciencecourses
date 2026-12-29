# 6.4 Linear independence

**Question.** Are $(1,2,3)$, $(4,5,6)$ and $(7,8,9)$ independent?

**You need:** 6.3. **You get:** the test for redundant vectors.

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
a, b, c = np.array([1, 2, 3]), np.array([4, 5, 6]), np.array([7, 8, 9])
plt.figure(figsize=(7, 6))
ax = space(10, 18, -35)
planes(ax, [(1, -2, 1, 0)], [GRAY], 10, alpha=0.35)
arrow3(ax, a, BLUE, label='a'); arrow3(ax, b, ORANGE, label='b'); arrow3(ax, c, '#1b9e5a', label='c')
ax.legend(loc='upper left'); ax.set_title('three arrows in one plane')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Vectors are **independent** when the only combination giving zero has all weights zero:

$$x_1 v_1 + \dots + x_k v_k = 0 \;\Rightarrow\; x_1 = \dots = x_k = 0 \tag{1}$$

That is: the null space of the matrix of columns is only $\{0\}$. Otherwise one vector is a combination of the others and adds nothing to the span.

## Compute

```python
M = np.column_stack([a, b, c])
n = special_solutions(M)[:, 0]
print(f'rank {np.linalg.matrix_rank(M)}; weights that give zero: {show(n, 2)}')
```

```text
rank 2; weights that give zero: [1 -2 1]
```

## Check

```python
twice = 2 * b - a
print('2b - a = ' + show(twice, 0))
check(np.array_equal(twice, c), 'c = 2b - a')
check(np.linalg.matrix_rank(M) == 2 and np.linalg.norm(M @ n) < 1e-12, 'dependent')
```

```text
2b - a = [7 8 9]
```

### Answer

No: $c = 2b - a$.

## Limits

More than $n$ vectors of $\mathbb{R}^n$ are always dependent. No two of these three are multiples of each other: dependence is a property of the whole set.

## Exercises

1. Can a set containing the zero vector be independent?
2. Are $(1,0,0)$, $(1,1,0)$, $(1,1,1)$ independent?

### Solutions

1. No.
2. Yes: the matrix is triangular with non-zero diagonal.

## Summary

- Independent: no vector is built from the others.
- Test: the null space of the columns is zero.
