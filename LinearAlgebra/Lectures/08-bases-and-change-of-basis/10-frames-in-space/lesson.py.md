# 8.10 Frames in 3D: camera, robot, aircraft

**Question.** A camera stands at $(1, 2, 0)$, turned by $90°$ about the vertical. Where, as the camera sees it, is an object at $(1, 5, 1)$?

**You need:** 2.8, 2.9, 8.9. **You get:** how to change frame: a new origin and a new basis.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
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
```

```python
R = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
centre, p = np.array([1, 2, 0]), np.array([1, 5, 1])

plt.figure(figsize=(7, 6))
ax = space(4, 30, -25)
arrow3(ax, [1.5, 0, 0], GRAY); arrow3(ax, [0, 1.5, 0], GRAY); arrow3(ax, [0, 0, 1.5], GRAY)
for j, color, label in ((0, BLUE, 'camera x'), (1, ORANGE, 'camera y'), (2, '#1b9e5a', 'camera z')):
    axis_arrow = 1.5 * R[:, j]
    ax.quiver(centre[0], centre[1], centre[2], axis_arrow[0], axis_arrow[1], axis_arrow[2], color=color, label=label, linewidth=2)
ax.scatter([p[0]], [p[1]], [p[2]], color=BLACK, s=60); ax.text(p[0], p[1], p[2], 'object')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The columns of $R$ are the camera's axes written in the world, $c$ its position. A point with camera coordinates $q$ is at

$$p = R\,q + c \tag{1}$$

so

$$q = R^\mathsf{T}(p - c) \tag{2}$$

First move the origin, then change the basis. With homogeneous coordinates (2.9) both fit one 4×4 matrix.

## Compute

```python
q = R.T @ (p - centre)
print('seen by the camera: ' + show(q, 2))

pose = np.array([[0, -1, 0, 1], [1, 0, 0, 2], [0, 0, 1, 0], [0, 0, 0, 1]])
h = np.linalg.solve(pose, [1, 5, 1, 1])
print('with the 4 by 4 matrix: ' + show(h, 2))
```

```text
seen by the camera: [3 0 1]
with the 4 by 4 matrix: [3 0 1 1]
```

## Check

```python
back = R @ q + centre
print('back in the world: ' + show(back, 2))
check(np.array_equal(back, p), 'the same point')
check(np.linalg.norm(q - [3, 0, 1]) < 1e-12, '(3, 0, 1)')
```

```text
back in the world: [1 5 1]
```

### Answer

At $(3, 0, 1)$ in the camera's frame: 3 along its $x$ axis, 1 up.

## Limits

Cameras name their axes in different ways (some look along $z$, some along $-z$). The formulas are the same; the meaning of the columns must be agreed.

## Exercises

1. Where does the camera see its own position?
2. What is the inverse of the pose $(R, c)$?

### Solutions

1. $(0,0,0)$.
2. The pose $(R^\mathsf{T}, -R^\mathsf{T}c)$.

## Summary

- A frame is an origin and a basis.
- World to frame: subtract the origin, multiply by $R^\mathsf{T}$.
