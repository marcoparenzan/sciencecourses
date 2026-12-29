# 11.4 Computing by elimination

**Question.** What is the determinant of the matrix of 5.2?

**You need:** 11.3, 5.6. **You get:** the practical way.

## The picture

Elimination is a sequence of shears; they keep volumes:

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
```

```python
A = np.array([[1, 2, 1], [3, 8, 1], [0, 4, 1]])
U = np.array([[1, 2, 1], [0, 2, -2], [0, 0, 5]])

def box(ax, M):
    def corner(i):
        return M @ [i & 1, (i >> 1) & 1, (i >> 2) & 1]
    for i in range(8):
        for bit in (1, 2, 4):
            if i & bit == 0:
                p, q = corner(i), corner(i | bit)
                ax.plot([p[0], q[0]], [p[1], q[1]], [p[2], q[2]], color=BLUE, linewidth=1.5)

plt.figure(figsize=(12, 5))
ax = space(10, 18, -55, (1, 2, 1)); box(ax, A); ax.set_title('box on the columns of A')
ax = space(10, 18, -55, (1, 2, 2)); box(ax, U); ax.set_title('box on the columns of U')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $PA = LU$ and $\det L = 1$:

$$\det A = \pm \prod_i u_{ii} \tag{1}$$

the sign given by the number of row exchanges. A triangular matrix has the product of its diagonal as determinant.

## Compute

```python
print(f'pivots: {U[0, 0]}, {U[1, 1]}, {U[2, 2]}, product {U[0, 0] * U[1, 1] * U[2, 2]}')
print(f'Det(A) = {num(np.linalg.det(A))}')
```

```text
pivots: 1, 2, 5, product 10
Det(A) = 10
```

## Check

```python
c0, c1, c2 = A[:, 0], A[:, 1], A[:, 2]
cross = np.cross(c1, c2)
print(f'triple product: {c0 @ cross}')
check(c0 @ cross == 10 and abs(np.linalg.det(A) - 10) < 1e-12, '10')
```

```text
triple product: 10
```

### Answer

10, the product of the pivots.

## Limits

The determinant over- or underflows easily for large matrices; use the sum of the logarithms of the pivots. It is not a test of near singularity (4.8).

## Exercises

1. What if a pivot is zero and no exchange helps?
2. $\det$ after exchanging two rows of $A$?

### Solutions

1. $\det A = 0$.
2. $-10$.

## Summary

- Eliminate, multiply the pivots, mind the sign.
