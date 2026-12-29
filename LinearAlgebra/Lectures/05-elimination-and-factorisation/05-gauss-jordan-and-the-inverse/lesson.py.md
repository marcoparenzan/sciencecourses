# 5.5 Gauss-Jordan and the inverse

**Question.** How do we compute the inverse of $\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{bmatrix}$?

**You need:** 3.6, 5.3. **You get:** elimination that goes on until the identity appears.

## The picture

The columns of the inverse are the arrows that $A$ sends to the basis arrows:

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
def rref(A):
    """The reduced row echelon form of A and the numbers of its pivot columns."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    R[np.abs(R) < 1e-12] = 0
    return R, pivots
```

```python
A = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
Ai = np.linalg.inv(A)

plt.figure(figsize=(7, 6))
ax = space(1.2, 25, -55)
for j, color in enumerate([BLUE, ORANGE, '#1b9e5a']):
    arrow3(ax, Ai[:, j], color, label=f'goes to e{j + 1}')
    arrow3(ax, np.eye(3)[:, j], GRAY, width=1)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$AX = I$ is three systems with the same matrix, one for each column. Solve them together: eliminate on $[A \mid I]$ below **and above** the pivots, and divide by them:

$$[\,A \mid I\,] \;\longrightarrow\; [\,I \mid A^{-1}\,] \tag{1}$$

## Compute

```python
augmented = np.column_stack([A, np.eye(3)])
R, pivots = rref(augmented)
print(showm(R, 2))
right = R[:, 3:]
```

```text
[ 1  0  0  0.75  0.5  0.25 ]
[ 0  1  0   0.5    1   0.5 ]
[ 0  0  1  0.25  0.5  0.75 ]
```

## Check

```python
print('4 A^-1 =\n' + showm(4 * right))
product = A @ right
check(np.abs(product - np.eye(3)).max() < 1e-12, 'A X = I')
check(abs(right[0, 0] - 0.75) < 1e-12 and abs(right[1, 1] - 1) < 1e-12, 'the entries of the answer')
```

```text
4 A^-1 =
[ 3  2  1 ]
[ 2  4  2 ]
[ 1  2  3 ]
```

### Answer

$A^{-1} = \tfrac14\begin{bmatrix}3&2&1\\2&4&2\\1&2&3\end{bmatrix}$.

## Limits

The inverse costs about three times one solve and is usually less accurate. Compute it when the inverse itself is wanted, not to solve.

## Exercises

1. What happens with a singular matrix?
2. Invert $\begin{bmatrix}2&1\\5&3\end{bmatrix}$.

### Solutions

1. The left half never becomes $I$: a row of zeros appears.
2. $\begin{bmatrix}3&-1\\-5&2\end{bmatrix}$.

## Summary

- Gauss-Jordan reduces $[A \mid I]$ to $[I \mid A^{-1}]$.
- Column $j$ of the inverse solves $Ax = e_j$.
