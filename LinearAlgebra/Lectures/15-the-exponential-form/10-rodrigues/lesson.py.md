# 15.10 Rotations in 3D: axis, angle, Rodrigues' formula

**Question.** Where does $(1,0,0)$ go under a turn of $120^\circ$ about $(1,1,1)$?

**You need:** 15.9. **You get:** a rotation from its axis and angle.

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
from scipy.linalg import expm

def rot(axis, angle):
    n = np.array(axis) / np.linalg.norm(axis)
    N = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return np.eye(3) + np.sin(angle) * N + (1 - np.cos(angle)) * (N @ N)

t = np.linspace(0, 2 * np.pi / 3, 60)
path = np.array([rot([1, 1, 1], a) @ [1, 0, 0] for a in t])
plt.figure(figsize=(7, 6))
ax = space(1.1, 30, 20)
ax.plot(path[:, 0], path[:, 1], path[:, 2], color=GRAY, linewidth=2)
arrow3(ax, [1, 1, 1], BLACK, label='axis'); arrow3(ax, [1, 0, 0], BLUE, label='start'); arrow3(ax, path[-1], ORANGE, label='end')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For a unit axis $n$, let $N x = n \times x$. Since $N^3 = -N$, the series collapses:

$$R = e^{\theta N} = I + \sin\theta\, N + (1 - \cos\theta)\,N^2 \tag{1}$$

The angle can be recovered from $\operatorname{tr}R = 1 + 2\cos\theta$.

## Compute

```python
R = rot([1, 1, 1], 2 * np.pi / 3)
print('R =\n' + showm(R))
print(f'angle from the trace: {num(np.degrees(np.arccos((np.trace(R) - 1) / 2)), 2)}')
```

```text
R =
[ 0  0  1 ]
[ 1  0  0 ]
[ 0  1  0 ]
angle from the trace: 120
```

## Check

```python
n = 1 / np.sqrt(3)
N = np.array([[0, -n, n], [n, 0, -n], [-n, n, 0]])
check(np.abs(R - expm(2 * np.pi / 3 * N)).max() < 1e-12, 'Rodrigues = exponential')
check(np.linalg.norm(R @ [1, 0, 0] - [0, 1, 0]) < 1e-12, 'x goes to y')
print('the axes are permuted')
```

```text
the axes are permuted
```

### Answer

To $(0,1,0)$: that turn permutes the three axes.

## Limits

Axis and angle are not unique at $0^\circ$, and jump at $180^\circ$; software often uses quaternions.

## Exercises

1. Trace of a half turn?
2. Do turns about different axes commute?

### Solutions

1. $-1$.
2. In general no.

## Summary

- Every rotation of space has an axis and an angle.
