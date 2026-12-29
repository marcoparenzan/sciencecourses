# 9.2 Orthogonal complements

**Question.** Split $(3,0,3)$ into a part along $(1,2,2)$ and a part at right angles to it.

**You need:** 9.1, 7.2. **You get:** the split of a space into two perpendicular parts.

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
```

```python
a, v = np.array([1, 2, 2]), np.array([3, 0, 3])
along = (v @ a) / (a @ a) * a
rest = v - along
plt.figure(figsize=(7, 6))
ax = space(3, 22, -10)
planes(ax, [(1, 2, 2, 0)], [GRAY], 3, alpha=0.3)
arrow3(ax, v, BLACK, label='v'); arrow3(ax, along, BLUE, label='along a'); arrow3(ax, rest, ORANGE, label='in the plane')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **orthogonal complement** $S^\perp$ holds all vectors at right angles to $S$. In $\mathbb{R}^n$:

$$\dim S + \dim S^\perp = n, \qquad (S^\perp)^\perp = S \tag{1}$$

and every $v$ splits in exactly one way as $v = s + t$ with $s \in S$, $t \in S^\perp$. The complement of the span of the columns of $A$ is $N(A^\mathsf{T})$.

## Compute

```python
complement = special_solutions([[1, 2, 2]])
print('basis of the complement:\n' + showm(complement))
print(f'along = {show(along, 2)}, rest = {show(rest, 2)}')
```

```text
basis of the complement:
[ -2  -2 ]
[  1   0 ]
[  0   1 ]
along = [1 2 2], rest = [2 -2 1]
```

## Check

```python
print(f'a.rest = {num(a @ rest, 2)}')
check(abs(a @ rest) < 1e-12 and complement.shape[1] == 2, 'complement')
check(np.linalg.norm(along - [1, 2, 2]) < 1e-12 and np.linalg.norm(rest - [2, -2, 1]) < 1e-12, 'the two parts')
```

```text
a.rest = 0
```

### Answer

$(3,0,3) = (1,2,2) + (2,-2,1)$.

## Limits

A complement is not the set-theoretic "everything else": $S^\perp$ is a subspace, and most vectors are in neither.

## Exercises

1. What is the complement of the whole space?
2. Of the plane $x = 0$?

### Solutions

1. $\{0\}$.
2. The $x$ axis.

## Summary

- $S \oplus S^\perp$ is the whole space.
- Dimensions add up.
