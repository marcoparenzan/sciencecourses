# 5.2 Each step is a matrix

**Question.** Is there one matrix that performs all the elimination of $A = \begin{bmatrix}1&2&1\\3&8&1\\0&4&1\end{bmatrix}$?

**You need:** 3.3, 5.1. **You get:** row operations as multiplications on the left.

## The picture

Each step is a shear (2.5) of the space where the columns live:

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
A = np.array([[1, 2, 1], [3, 8, 1], [0, 4, 1]])
E21 = np.array([[1, 0, 0], [-3, 1, 0], [0, 0, 1]])

plt.figure(figsize=(12, 5))
for k, M, title in ((1, A, 'columns of A'), (2, E21 @ A, 'after the first step')):
    ax = space(6.5, 25, -20, (1, 2, k))
    arrow3(ax, M[:, 0], BLUE, width=4); arrow3(ax, M[:, 1], ORANGE); arrow3(ax, M[:, 2], '#1b9e5a')
    ax.set_title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

After the step the blue column has lost its second component.

## Equations

"Subtract 3 times row 1 from row 2" is the matrix $E_{21}$: the identity with $-3$ in row 2, column 1. Then "subtract 2 times row 2 from row 3" is $E_{32}$:

$$E_{32}E_{21}A = U \tag{1}$$

where $U$ is **upper triangular**. The single matrix is $E = E_{32}E_{21}$.

## Compute

```python
E32 = np.array([[1, 0, 0], [0, 1, 0], [0, -2, 1]])
E = E32 @ E21
U = E @ A
print('E =\n' + showm(E))
print('U =\n' + showm(U))
```

```text
E =
[  1   0  0 ]
[ -3   1  0 ]
[  6  -2  1 ]
U =
[ 1  2   1 ]
[ 0  2  -2 ]
[ 0  0   5 ]
```

## Check

```python
check(np.array_equal(U, [[1, 2, 1], [0, 2, -2], [0, 0, 5]]), 'U')
check(np.array_equal(E, [[1, 0, 0], [-3, 1, 0], [6, -2, 1]]), 'E')
print(f'rank before and after: {np.linalg.matrix_rank(A)} {np.linalg.matrix_rank(U)}')
```

```text
rank before and after: 3 3
```

### Answer

Yes: $E = \begin{bmatrix}1&0&0\\-3&1&0\\6&-2&1\end{bmatrix}$.

## Limits

The 6 in the corner of $E$ is no multiplier of any step: the steps interfere. Their inverses, in the opposite order, do not (5.6).

## Exercises

1. What matrix undoes $E_{21}$?
2. Do row operations act on the left or on the right?

### Solutions

1. The same with $+3$.
2. On the left. Multiplying on the right combines columns.

## Summary

- A row operation is a multiplication on the left.
- All of elimination is one matrix $E$, with $EA = U$.
