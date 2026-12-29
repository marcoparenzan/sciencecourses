# 10.1 Why orthonormal coordinates are free

**Question.** What are the coordinates of $(5,10)$ in the basis $(0.6, 0.8)$, $(-0.8, 0.6)$?

**You need:** 8.4, 9.3. **You get:** coordinates without solving a system.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
q1, q2, v = np.array([0.6, 0.8]), np.array([-0.8, 0.6]), np.array([5, 10])
c1, c2 = q1 @ v, q2 @ v
plt.figure()
transformed_grid(np.column_stack([q1, q2]), extent=12, color='#dddddd')
arrow(c1 * q1, BLUE, label='c1 q1')
arrow(c2 * q2, ORANGE, start=c1 * q1, label='c2 q2')
arrow(v, BLACK, label='v')
plt.axis('equal'); plt.xlim(-3, 10); plt.ylim(-1, 12); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The basis is **orthonormal** when $q_i \cdot q_j$ is 1 for $i = j$ and 0 otherwise. Taking the product of $v = \sum c_i q_i$ with $q_j$:

$$c_j = q_j \cdot v, \qquad v = \sum_j (q_j\cdot v)\,q_j \tag{1}$$

and the length is read from the coordinates: $\lVert v\rVert^2 = \sum c_j^2$.

## Compute

```python
print(f'c1 = {num(c1)}, c2 = {num(c2)}')
print(f'|v|^2 = {num(v @ v)}, c1^2 + c2^2 = {num(c1 * c1 + c2 * c2)}')
```

```text
c1 = 11, c2 = 2
|v|^2 = 125, c1^2 + c2^2 = 125
```

## Check

```python
solved = np.linalg.solve(np.column_stack([q1, q2]), v)
print('by solving the system: ' + show(solved, 4))
check(abs(c1 - 11) < 1e-12 and abs(c2 - 2) < 1e-12, '(11, 2)')
check(np.linalg.norm(solved - [c1, c2]) < 1e-12, 'same')
```

```text
by solving the system: [11 2]
```

### Answer

$(11, 2)$: two dot products.

## Limits

The shortcut (1) is **wrong** for a basis that is not orthonormal (8.4).

## Exercises

1. What if the basis is orthogonal but not of length 1?
2. Coordinates of $q_1$?

### Solutions

1. $c_j = q_j\cdot v / q_j\cdot q_j$.
2. $(1, 0)$.

## Summary

- Orthonormal: coordinates are dot products.
- Lengths are preserved.
