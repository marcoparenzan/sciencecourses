# 1.6 Lines and planes through the origin, and away from it

**Question.** How far from the origin is the plane $x + 2y + 2z = 6$, and which of its points is the closest?

**You need:** 1.3, 1.5. **You get:** the two descriptions of lines and planes: by directions and by a normal.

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
n = np.array([1, 2, 2])
d = 6
closest = d / np.dot(n, n) * n

plt.figure(figsize=(7, 6))
ax = space(4, 20, 25)
planes(ax, [[1, 2, 2, 0], [1, 2, 2, 6]], [GRAY, BLUE], 4)
arrow3(ax, closest, BLACK, 'to the closest point')
ax.plot([closest[0]], [closest[1]], [closest[2]], 'o', color=BLACK)
ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_zlabel('z'); ax.set_title('grey: through the origin; blue: away from it')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**By directions** (a start and the arrows we may follow):

$$\text{line: } p + t\,u, \qquad \text{plane: } p + s\,u + t\,w \tag{1}$$

**By a normal** $n$ (the arrow at right angles):

$$n \cdot x = d \tag{2}$$

With $d = 0$ the set contains the origin; otherwise it is the same set, shifted. The closest point to the origin lies along $n$, at $x = c\,n$; putting it in (2) gives $c = d / (n\cdot n)$, so the distance is

$$\text{distance} = \frac{\lvert d \rvert}{\lVert n \rVert} \tag{3}$$

## Compute

```python
print('closest point: ' + show(closest, 4))
print(f'distance: {num(abs(d) / np.linalg.norm(n))}')
```

```text
closest point: [0.6667 1.3333 1.3333]
distance: 2
```

The same plane by directions: two arrows at right angles to $n$.

```python
u, w = np.array([2, -1, 0]), np.array([2, 0, -1])
print(f'n.u = {np.dot(n, u)}, n.w = {np.dot(n, w)}')
for s in [-1, 0, 1]:
    x = closest + s * u + 2 * w
    print(f'{show(x, 3)}  n.x = {num(np.dot(n, x), 3)}')
    check(abs(np.dot(n, x) - d) < 1e-9, 'the point is on the plane')
```

```text
n.u = 0, n.w = 0
[2.667 2.333 -0.667]  n.x = 6
[4.667 1.333 -0.667]  n.x = 6
[6.667 0.333 -0.667]  n.x = 6
```

## Check

No other point of the plane is nearer:

```python
rng = np.random.default_rng(1)
best = np.inf
for i in range(1000):
    s, t = 4 * rng.random() - 2, 4 * rng.random() - 2
    x = closest + s * u + t * w
    best = min(best, np.linalg.norm(x))
print(f'smallest of 1000 random points: {num(best)}')
check(best >= np.linalg.norm(closest) - 1e-12, 'no point is closer')
```

```text
smallest of 1000 random points: 2.0063
```

### Answer

The distance is 2, at the point $(2/3, 4/3, 4/3)$.

## Limits

In space one equation gives a plane, not a line: a line needs two equations (4.3), or a point and a direction.

## Exercises

1. Write the line through $(1, 1)$ with direction $(2, 1)$ as one equation.
2. How far from the origin is $3x + 4y = 10$?

### Solutions

1. The normal is $(1, -2)$: $x - 2y = -1$.
2. $10/5 = 2$.

## Summary

- Directions build a set; a normal tests membership.
- Through the origin: $d = 0$.
- The distance from the origin is $\lvert d\rvert / \lVert n\rVert$.
