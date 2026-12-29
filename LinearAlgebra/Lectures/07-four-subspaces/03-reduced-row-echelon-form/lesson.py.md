# 7.3 Reduced row echelon form

**Question.** What is left of $\begin{bmatrix}1&2&2&2\\2&4&6&8\\3&6&8&10\end{bmatrix}$ when elimination goes as far as it can?

**You need:** 5.5. **You get:** pivots, free columns, and the null space read off.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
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
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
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
A = np.array([[1, 2, 2, 2], [2, 4, 6, 8], [3, 6, 8, 10]])
R, pivots = rref(A)
plt.figure(figsize=(10, 3.6))
for k, M, title in ((1, A, 'A'), (2, R, 'R = rref(A)')):
    plt.subplot(1, 2, k)
    plt.imshow(M, extent=(0, 4, 0, 3), vmin=-10, vmax=10, interpolation='nearest', aspect='auto')
    for i in range(3):
        for j in range(4):
            plt.text(j + 0.4, 2.45 - i, num(M[i, j], 1))
    plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

In the **reduced row echelon form** every pivot is 1, is the only non-zero of its column, and each pivot is to the right of the one above.

$$R = \begin{bmatrix}1&2&0&-2\\0&0&1&2\\0&0&0&0\end{bmatrix} \tag{1}$$

Columns 1 and 3 have **pivots**; columns 2 and 4 are **free**. A free column is a combination of the pivot columns before it, with the weights written in $R$.

## Compute

```python
print(showm(R))
print('pivot columns (from 0): [' + ' '.join(str(p) for p in pivots) + ']')
print('null space:\n' + showm(special_solutions(A)))
```

```text
[ 1  2  0  -2 ]
[ 0  0  1   2 ]
[ 0  0  0   0 ]
pivot columns (from 0): [0 2]
null space:
[ -2   2 ]
[  1   0 ]
[  0  -2 ]
[  0   1 ]
```

## Check

The relations read in $R$ hold for the columns of $A$:

```python
c2 = 2 * A[:, 0]
c4 = -2 * A[:, 0] + 2 * A[:, 2]
print(f'2 col1 = {show(c2, 0)}, -2 col1 + 2 col3 = {show(c4, 0)}')
check(np.array_equal(c2, A[:, 1]) and np.array_equal(c4, A[:, 3]), 'free columns')
check(pivots == [0, 2], 'pivots 1 and 3')
```

```text
2 col1 = [2 4 6], -2 col1 + 2 col3 = [2 8 10]
```

### Answer

The matrix (1), with two pivots: the rank is 2.

## Limits

$R$ is unique, but in floating point the decision "this is zero" uses a tolerance, and the form is fragile. For numerical rank use singular values (17.8).

## Exercises

1. What is the rref of an invertible matrix?
2. How many special solutions has a 3×4 matrix of rank 2?

### Solutions

1. $I$.
2. Two, one for each free column.

## Summary

- rref shows pivots, free variables and dependencies at a glance.
- Row operations keep the relations among columns.
