# 7.9 A = CR: independent columns times row echelon form

**Question.** In $\begin{bmatrix}2&4&-1&1\\1&2&3&4\\1&2&1&2\end{bmatrix}$ only some columns bring something new. How is the whole matrix built from them, and why are there as many independent rows as columns?

**You need:** 7.3, 7.5, 7.8. **You get:** a factorisation that shows the rank.

## The picture

The four columns are arrows in space. They all lie in one plane: two of them are enough.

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
```

```python
A = np.array([[2, 4, -1, 1], [1, 2, 3, 4], [1, 2, 1, 2]], dtype=float)
plt.figure(figsize=(7, 6))
ax = space(4, 20, -50)
for j, color in ((1, GRAY), (0, BLUE), (2, ORANGE), (3, GREEN)):
    arrow3(ax, A[:, j], color, label=f'column {j + 1}')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Go through the columns from left to right and keep each one that is **not** a combination of those already kept. Put the kept columns in $C$ ($m\times r$). Every column of $A$ is a combination of them; write its coefficients as the matching column of $R$ ($r\times n$):

$$A = CR \tag{1}$$

$R$ is the reduced row echelon form of $A$ (7.3) without its zero rows, and the columns of $C$ are the **pivot columns**.

Now read (1) **by rows**: each row of $A$ is a combination of the rows of $R$, with coefficients from $C$. The rows of $R$ are independent, because they contain the identity in the pivot columns; and because the columns of $C$ are independent, each row of $R$ is in turn a combination of the rows of $A$. So the row space has dimension $r$ too:

$$\text{row rank} = \text{column rank} = r \tag{2}$$

## Compute

```python
def rref(A):
    """Reduced row echelon form and the pivot columns."""
    E = np.array(A, dtype=float)
    rows, cols = E.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(E[r:, c])))
        if abs(E[best, c]) < 1e-10:
            continue
        E[[r, best]] = E[[best, r]]
        E[r] = E[r] / E[r, c]
        for i in range(rows):
            if i != r:
                E[i] = E[i] - E[i, c] * E[r]
        pivots.append(c)
        r += 1
    return E, pivots

E, pivots = rref(A)
r = len(pivots)
C = A[:, pivots]
R = E[:r, :]
print(f'pivot columns: {show(np.array(pivots) + 1, 0)}, rank {r}')
print('C =\n' + showm(C))
print('R =\n' + showm(R))
```

```text
pivot columns: [1 3], rank 2
C =
[ 2  -1 ]
[ 1   3 ]
[ 1   1 ]
R =
[ 1  2  0  1 ]
[ 0  0  1  1 ]
```

## Check

The product gives $A$ back, and the transpose has the same rank.

```python
check(np.linalg.norm(C @ R - A) < 1e-9, 'A = CR')
check(np.linalg.matrix_rank(A) == r and np.linalg.matrix_rank(A.T) == r, 'row rank = column rank')
print(f'rank of A {np.linalg.matrix_rank(A)}, of its transpose {np.linalg.matrix_rank(A.T)}')
```

```text
rank of A 2, of its transpose 2
```

### Answer

Columns 1 and 3 are enough. Column 2 is twice column 1, and column 4 is column 1 plus column 3: that is exactly what the rows of $R$ say, $(1,2,0,1)$ and $(0,0,1,1)$. Read by rows, the same product shows that $A$ has two independent rows, as many as its independent columns.

## Limits

$C$ is made of real columns of $A$, which keeps their meaning, but the decision "is this column new?" is fragile with rounded data: a pivot of $10^{-12}$ may be noise. The singular value decomposition measures how new each direction is (17.2, 17.5).

## Exercises

1. Write $C$ and $R$ for $\begin{bmatrix}1&2\\3&6\end{bmatrix}$.
2. All the columns of $A$ are independent. What are $C$ and $R$?

### Solutions

1. $C = \begin{bmatrix}1\\3\end{bmatrix}$, $R = \begin{bmatrix}1&2\end{bmatrix}$: the rank one piece of 7.8.
2. $C = A$ and $R = I$.

## Summary

- $A = CR$: the independent columns, times the recipe that rebuilds all of them.
- The same product read by rows gives row rank = column rank.
