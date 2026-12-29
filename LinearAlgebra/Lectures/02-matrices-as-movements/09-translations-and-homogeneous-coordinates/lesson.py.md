# 2.9 Translations and homogeneous coordinates

**Question.** Turn the point $(3, 1)$ by $90°$ about the point $(2, 1)$, not about the origin. Can one matrix do it?

**You need:** 2.2, 2.4. **You get:** the trick that turns translations into matrices, used by all computer graphics.

## The picture

A translation is not linear: it moves the origin. But put the plane at height 1 in space. A **shear** of space slides that level sideways:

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
def space(radius=3, elevation=22, azimuth=-60, cell=(1, 1, 1)):
    """3-D axes: a box of half side radius, seen from this direction."""
    ax = plt.subplot(*cell, projection='3d')
    ax.set_xlim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_ylim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_zlim(-radius, radius)
    ax.view_init(elevation, azimuth)
    return ax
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
T = np.array([[1, 0, 2], [0, 1, 1], [0, 0, 1]])
square = np.array([[0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], [0, 0, 1]])

plt.figure(figsize=(7, 6))
ax = space(2.5, 18, -70)
ax.plot(square[:, 0], square[:, 1], square[:, 2], color=GRAY, linewidth=2, label='on the level z = 1')
moved = square @ T.T
ax.plot(moved[:, 0], moved[:, 1], moved[:, 2], color=BLUE, linewidth=2, label='after the shear')
for p in square:
    ax.plot([0, p[0]], [0, p[1]], [0, p[2]], color='#cccccc', linewidth=0.8)
ax.plot([0], [0], [0], 'o', color=BLACK)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A point $(x, y)$ is written $(x, y, 1)$: **homogeneous coordinates**. Then

$$\begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix}x\\y\\1\end{bmatrix} = \begin{bmatrix}x + t_x\\y + t_y\\1\end{bmatrix} \tag{1}$$

To turn about $c$: bring $c$ to the origin, turn, bring it back:

$$M = T(c)\;R(\theta)\;T(-c) \tag{2}$$

read from right to left.

## Compute

```python
def shift(x, y):
    return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]])

turn = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
M = shift(2, 1) @ (turn @ shift(-2, -1))
print(showm(M))
q = M @ [3, 1, 1]
print('(3, 1) goes to ' + show(q))

plt.figure()
plt.plot([2], [1], 'o', color=BLACK, label='centre')
arrow([1, 0], BLUE, 'before', start=(2, 1))
arrow([q[0] - 2, q[1] - 1], ORANGE, 'after', start=(2, 1))
plt.axis('equal'); plt.grid(True); plt.xlim(0, 4); plt.ylim(0, 3); plt.legend(loc='upper left')
plt.show()
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
[ 0  -1   3 ]
[ 1   0  -1 ]
[ 0   0   1 ]
(3, 1) goes to [2.0000 2.0000 1.0000]
```

## Check

The centre does not move, and the distance to it is kept:

```python
print('centre goes to ' + show(M @ [2, 1, 1]))
check(np.array_equal(M @ [2, 1, 1], [2, 1, 1]), 'centre fixed')
check(np.array_equal(q, [2, 2, 1]), '(2, 2)')
```

```text
centre goes to [2.0000 1.0000 1.0000]
```

### Answer

Yes: one 3×3 matrix. The point goes to $(2, 2)$.

## Limits

The price is one extra coordinate. In space we use 4×4 matrices, and the same extra coordinate then also gives perspective.

## Exercises

1. What is the inverse of $T(t_x, t_y)$?
2. Is the matrix $M$ a rotation of the plane in the sense of 2.4?

### Solutions

1. $T(-t_x, -t_y)$.
2. No: it does not keep the origin. It is a rotation followed by a translation.

## Summary

- A translation is a shear one dimension higher.
- Append a 1 to the point; put the shift in the last column.
- Any rigid movement is then one matrix, and they multiply.
