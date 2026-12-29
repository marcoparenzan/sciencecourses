# 5.6 A = LU

**Question.** Elimination turned $A$ into $U$. What turns $U$ back into $A$?

**You need:** 5.2. **You get:** the first great factorisation.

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
L = np.array([[1, 0, 0], [3, 1, 0], [0, 2, 1]])
U = np.array([[1, 2, 1], [0, 2, -2], [0, 0, 5]])

plt.figure(figsize=(12, 3.8))
for k, M, title in ((1, A, 'A'), (2, L, 'L: below'), (3, U, 'U: above')):
    plt.subplot(1, 3, k)
    plt.imshow(M, extent=(0, 3, 0, 3), vmin=-8, vmax=8, interpolation='nearest', aspect='auto')
    for i in range(3):
        for j in range(3):
            plt.text(j + 0.4, 2.45 - i, str(M[i, j]))
    plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

From $E_{32}E_{21}A = U$, undo the steps in reverse order:

$$A = E_{21}^{-1}E_{32}^{-1}\,U = LU \tag{1}$$

$L$ is lower triangular with ones on the diagonal, and **its entries are exactly the multipliers**: 3 in position (2,1), 2 in position (3,2).

## Compute

```python
print('L U =\n' + showm(L @ U))
total = np.zeros((3, 3))
for k in range(3):
    total = total + np.outer(L[:, k], U[k, :])
print('as a sum of pieces:\n' + showm(total))
```

```text
L U =
[ 1  2  1 ]
[ 3  8  1 ]
[ 0  4  1 ]
as a sum of pieces:
[ 1  2  1 ]
[ 3  8  1 ]
[ 0  4  1 ]
```

## Check

```python
check(np.array_equal(L @ U, A), 'L U = A')
print(f'det A = {num(np.linalg.det(A), 2)}, product of the pivots = {U[0, 0] * U[1, 1] * U[2, 2]}')
```

```text
det A = 10, product of the pivots = 10
```

### Answer

The lower triangular matrix $L$ of the multipliers: $A = LU$.

## Limits

Without row exchanges not every invertible matrix has an LU factorisation: $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ has none. See 5.7.

## Exercises

1. Factor $\begin{bmatrix}2&1\\6&8\end{bmatrix}$.
2. How can the pivots be taken out of $U$?

### Solutions

1. $L = \begin{bmatrix}1&0\\3&1\end{bmatrix}$, $U = \begin{bmatrix}2&1\\0&5\end{bmatrix}$.
2. $A = LDU'$ with $D$ diagonal and $U'$ with ones.

## Summary

- Elimination is the factorisation $A = LU$.
- $L$ stores the multipliers, $U$ the pivots.
