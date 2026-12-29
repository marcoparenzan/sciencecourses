# 15.9 Generators of rotations: antisymmetric matrices

**Question.** Why is $e^A$ a rotation when $A^\mathsf{T} = -A$?

**You need:** 15.5, 10.2. **You get:** rotations as exponentials of velocities.

## The picture

$x' = Ax$ with $A$ antisymmetric moves every point at right angles to its position.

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
A = np.array([[0, -3, 2], [3, 0, -1], [-2, 1, 0]])
t = np.linspace(0, 2 * np.pi / np.sqrt(14), 90)
path = np.array([expm(s * A) @ [2, 0, 0] for s in t])
plt.figure(figsize=(7, 6))
ax = space(2.2, 25, -50)
ax.plot(path[:, 0], path[:, 1], path[:, 2], color=BLUE, linewidth=2)
arrow3(ax, np.array([1, 2, 3]) * 0.6, BLACK, label='axis (1,2,3)')
arrow3(ax, [2, 0, 0], ORANGE, label='start')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x^\mathsf{T}Ax = 0 \;\Rightarrow\; \frac{d}{dt}|x|^2 = 0 \tag{1}$$

and $(e^A)^\mathsf{T} e^A = e^{-A}e^{A} = I$, with $\det e^A = e^{\operatorname{tr}A} = 1$: a rotation.

## Compute

```python
R = expm(A)
print('R = e^A =\n' + showm(R))
print(f'det R = {num(np.linalg.det(R))}')
print(f'A (1,2,3) = {show(A @ [1, 2, 3], 2)}')
```

```text
R = e^A =
[ -0.6949   0.7135  0.0893 ]
[  -0.192  -0.3038  0.9332 ]
[   0.693   0.6313  0.3481 ]
det R = 1
A (1,2,3) = [0 0 0]
```

## Check

```python
check(np.abs(R.T @ R - np.eye(3)).max() < 1e-10, 'orthogonal')
check(abs(np.linalg.det(R) - 1) < 1e-10, 'no mirror')
check(np.linalg.norm(A @ [1, 2, 3]) == 0, 'axis')
print('a rotation about (1,2,3)')
```

```text
a rotation about (1,2,3)
```

### Answer

Because $e^A$ keeps lengths and has determinant 1.

## Limits

Mirrors are orthogonal but are not exponentials of real matrices: their determinant is $-1$.

## Exercises

1. Diagonal of an antisymmetric matrix?
2. How many free numbers in size 3?

### Solutions

1. Zeros.
2. Three: the angular velocity.

## Summary

- Antisymmetric matrices are rates of turning.
