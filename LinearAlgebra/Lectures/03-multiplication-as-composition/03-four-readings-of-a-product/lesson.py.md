# 3.3 Four readings of the same product

**Question.** Can $\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}5&6\\7&8\end{bmatrix}$ be computed in ways that teach something each?

**You need:** 3.2. **You get:** four views of $AB$; later lessons pick the one that makes them easy.

## The picture

The fourth reading splits the product into two flat maps, each squeezing the plane onto a line:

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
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
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
first = np.outer(A[:, 0], B[0, :])
second = np.outer(A[:, 1], B[1, :])

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); arrow(first[:, 1], ORANGE); arrow(first[:, 0], BLUE, width=5); plt.plot([0, 8], [0, 24], '--', color=GRAY, linewidth=0.8); plt.grid(True); plt.title('column 1 of A, row 1 of B')
plt.subplot(1, 2, 2); arrow(second[:, 1], ORANGE); arrow(second[:, 0], BLUE, width=5); plt.plot([0, 18], [0, 36], '--', color=GRAY, linewidth=0.8); plt.grid(True); plt.title('column 2 of A, row 2 of B')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

In each panel the two columns lie on one line: that is what a matrix of rank one looks like (7.8).

## Equations

With columns $a_k$ of $A$ and rows $\beta_k^\mathsf{T}$ of $B$:

| Reading | Formula |
|---|---|
| entries | $(AB)_{ij} = $ row $i$ of $A$ · column $j$ of $B$ |
| columns | column $j$ of $AB$ = $A\,b_j$ |
| rows | row $i$ of $AB$ = (row $i$ of $A$) $B$ |
| pieces | $AB = \sum_k a_k \beta_k^\mathsf{T}$ |

A column times a row, $a\,\beta^\mathsf{T}$, is a whole matrix: the **outer product**.

## Compute

```python
entries = np.array([[np.dot(A[i, :], B[:, j]) for j in range(2)] for i in range(2)])
columns = np.column_stack([A @ B[:, 0], A @ B[:, 1]])
rows = np.array([B.T @ A[0, :], B.T @ A[1, :]])
pieces = first + second
print('first piece:\n' + showm(first) + '\nsecond piece:\n' + showm(second))
print('sum:\n' + showm(pieces))
```

```text
first piece:
[  5   6 ]
[ 15  18 ]
second piece:
[ 14  16 ]
[ 28  32 ]
sum:
[ 19  22 ]
[ 43  50 ]
```

## Check

```python
for M in [entries, columns, rows, pieces]:
    check(np.array_equal(M, [[19, 22], [43, 50]]), '19 22 43 50')
print('all four readings agree')
```

```text
all four readings agree
```

### Answer

Yes: by entries, by columns, by rows and as a sum of rank-one pieces, always $\begin{bmatrix}19&22\\43&50\end{bmatrix}$.

## Limits

The four readings are the same multiplications in a different order. In floating point a different order can change the last digits.

## Exercises

1. How many rank-one pieces does a product of a $5\times3$ and a $3 \times 4$ have?
2. Write $\begin{bmatrix}1\\2\end{bmatrix}\begin{bmatrix}3&4\end{bmatrix}$.

### Solutions

1. Three.
2. $\begin{bmatrix}3&4\\6&8\end{bmatrix}$.

## Summary

- Entries to compute by hand; columns to see movements.
- Rows to see elimination (5.2).
- Pieces to see the SVD (17.3).
