# 3.2 Rows by columns, derived from composition

**Question.** Where does the rule "row times column" for $AB$ come from?

**You need:** 3.1. **You get:** the rule as a consequence, not as something to memorise.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
A = np.array([[2, -1], [1, 1]])
B = np.array([[1, 2], [0, 1]])
b1, b2 = B[:, 0], B[:, 1]

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(B, extent=2); arrow(b1, BLUE); arrow(b2, ORANGE); plt.axis('equal'); plt.xlim(-6, 6); plt.ylim(-6, 6); plt.title('columns of B')
plt.subplot(1, 2, 2); transformed_grid(A @ B, extent=2); arrow(A @ b1, BLUE); arrow(A @ b2, ORANGE); plt.axis('equal'); plt.xlim(-6, 6); plt.ylim(-6, 6); plt.title('columns of AB')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The first movement $B$ puts the basis arrows on $b_1, b_2$. The second movement $A$ carries those two arrows on.

## Equations

Column $j$ of $AB$ is where $e_j$ ends: $B$ sends it to column $b_j$, then $A$ moves that.

$$AB = \begin{bmatrix} A b_1 & A b_2 & \cdots \end{bmatrix} \tag{1}$$

By 2.1, $A b_j$ is the combination of the columns of $A$ with the entries of $b_j$ as weights. Reading component $i$:

$$(AB)_{ij} = \sum_k A_{ik} B_{kj} \tag{2}$$

That is row $i$ of $A$ times column $j$ of $B$.

## Compute

```python
print('A b1 = ' + show(A @ b1) + ', A b2 = ' + show(A @ b2))
by_columns = np.column_stack([A @ b1, A @ b2])
by_rule = np.zeros((2, 2))
for i in range(2):
    for j in range(2):
        for k in range(2):
            by_rule[i, j] += A[i, k] * B[k, j]
print(showm(by_columns))
print(showm(by_rule))
```

```text
A b1 = [2.0000 1.0000], A b2 = [3.0000 3.0000]
[ 2  3 ]
[ 1  3 ]
[ 2  3 ]
[ 1  3 ]
```

## Check

```python
check(np.array_equal(by_columns, by_rule), 'the two agree')
check(np.array_equal(by_rule, A @ B), 'and with the library')
print('equal')
```

```text
equal
```

### Answer

From asking where the basis arrows end after two movements. Here $AB = \begin{bmatrix}2&3\\1&3\end{bmatrix}$.

## Limits

The product of two $n\times n$ matrices computed by (2) takes $n^3$ multiplications. Faster algorithms exist; real libraries gain more from reading memory in blocks (3.9).

## Exercises

1. Compute $\begin{bmatrix}1&2\\0&1\end{bmatrix}\begin{bmatrix}1&0\\3&1\end{bmatrix}$.
2. What size is a $2\times3$ times a $3 \times 4$?

### Solutions

1. $\begin{bmatrix}7&2\\3&1\end{bmatrix}$.
2. $2 \times 4$.

## Summary

- Column $j$ of $AB$ is $A$ applied to column $j$ of $B$.
- The row-by-column rule follows from that.
