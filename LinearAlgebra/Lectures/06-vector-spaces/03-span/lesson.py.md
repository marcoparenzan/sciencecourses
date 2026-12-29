# 6.3 Span

**Question.** With $u = (1,0,1)$ and $v = (0,1,1)$, can we build $(2,3,5)$? And $(1,1,1)$?

**You need:** 1.3, 6.2. **You get:** the subspace that some vectors generate.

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
u, v = np.array([1, 0, 1]), np.array([0, 1, 1])
plt.figure(figsize=(7, 6))
ax = space(4.5, 30, -70)
planes(ax, [(1, 1, -1, 0)], [GRAY], 4.5, alpha=0.35)
arrow3(ax, u, BLUE, label='u'); arrow3(ax, v, ORANGE, label='v')
arrow3(ax, [2, 3, 5], BLACK, label='(2, 3, 5)')
arrow3(ax, [1, 1, 1], '#1b9e5a', label='(1, 1, 1)')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **span** of some vectors is the set of all their linear combinations:

$$\operatorname{span}(u, v) = \{\, a u + b v \,\} \tag{1}$$

It is the smallest subspace that contains them. Here it is the plane $z = x + y$.

## Compute

$w$ is in the span exactly when adding it does not raise the rank:

```python
def in_span(w):
    return bool(np.linalg.matrix_rank(np.column_stack([u, v, w])) == np.linalg.matrix_rank(np.column_stack([u, v])))

print(f'(2, 3, 5): {in_span([2, 3, 5])}')
print(f'(1, 1, 1): {in_span([1, 1, 1])}')
```

```text
(2, 3, 5): True
(1, 1, 1): False
```

## Check

```python
built = 2 * u + 3 * v
print('2u + 3v = ' + show(built, 0))
check(np.array_equal(built, [2, 3, 5]) and in_span([2, 3, 5]) and not in_span([1, 1, 1]), 'membership')
```

```text
2u + 3v = [2 3 5]
```

### Answer

$(2,3,5) = 2u + 3v$. $(1,1,1)$ cannot be built: it is off the plane $z = x+y$.

## Limits

Rank decided in floating point needs a tolerance: a vector very close to the plane may be counted in it.

## Exercises

1. What is the span of $(1, 2)$ and $(2, 4)$?
2. Can two vectors span $\mathbb{R}^3$?

### Solutions

1. The line through $(1,2)$.
2. No: at most a plane.

## Summary

- Span: all combinations.
- It is a subspace, a flat through the origin.
