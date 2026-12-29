# 9.7 The closest point is found at right angles

**Question.** How far is $(1,2,6)$ from the plane $z = x + y$?

**You need:** 9.4, 1.6. **You get:** why the projection is the minimum, by Pythagoras.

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
b, p, q = np.array([1, 2, 6]), np.array([2, 3, 5]), np.array([0, 3, 3])
plt.figure(figsize=(7, 6))
ax = space(6, 15, -5)
planes(ax, [(1, 1, -1, 0)], [GRAY], 6, alpha=0.35)
for point, color in ((b, BLACK), (p, '#1b9e5a'), (q, ORANGE)):
    ax.scatter([point[0]], [point[1]], [point[2]], color=color, s=60)
triangle = np.array([b, p, q, b])
ax.plot(triangle[:, 0], triangle[:, 1], triangle[:, 2], color=BLACK, linewidth=1.5)
for point, name in ((b, ' b'), (p, ' p'), (q, ' q')):
    ax.text(point[0], point[1], point[2], name)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

$b$, its projection $p$ and any other point $q$ of the plane make a right triangle.

## Equations

$$\lVert b - q\rVert^2 = \lVert b - p\rVert^2 + \lVert p - q\rVert^2 \tag{1}$$

because $b - p$ is normal to the plane and $p - q$ lies in it. So $\lVert b - q\rVert$ is smallest when $q = p$. From the normal $n$:

$$\text{distance} = \frac{\lvert n\cdot b - d\rvert}{\lVert n\rVert} \tag{2}$$

## Compute

```python
n = np.array([1, 1, -1])
distance = abs(n @ b) / np.linalg.norm(n)
print(f'distance = {num(distance)}')

def S(a, c):
    return (a - c) @ (a - c)

print(f'{S(b, q)} = {S(b, p)} + {S(p, q)}')
```

```text
distance = 1.7321
11 = 3 + 8
```

## Check

```python
check(S(b, q) == S(b, p) + S(p, q), 'Pythagoras')
check(abs(distance - np.sqrt(3)) < 1e-12 and abs(distance - np.sqrt(S(b, p))) < 1e-12, 'sqrt 3')
print('the two formulas agree')
```

```text
the two formulas agree
```

### Answer

$\sqrt3 \approx 1.732$.

## Limits

This holds for the Euclidean length. In other norms the closest point need not be at a right angle, nor unique.

## Exercises

1. How far is the origin from $x+y+z = 3$?
2. What is the closest point?

### Solutions

1. $\sqrt3$.
2. $(1,1,1)$.

## Summary

- Right angle ⇒ shortest, by Pythagoras.
