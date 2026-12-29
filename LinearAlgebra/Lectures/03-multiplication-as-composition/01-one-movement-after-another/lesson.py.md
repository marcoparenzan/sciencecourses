# 3.1 One movement after another

**Question.** We shear the plane with $S$ and then turn it by $90°$ with $R$. Is there a single matrix that does both at once?

**You need:** 2.4, 2.5. **You get:** the meaning of the product of two matrices.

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
S = np.array([[1, 1], [0, 1]])
R = np.array([[0, -1], [1, 0]])

def panel(k, M, title):
    plt.subplot(1, 3, k)
    transformed_grid(M, extent=2)
    arrow(M[:, 0], BLUE); arrow(M[:, 1], ORANGE)
    plt.axis('equal'); plt.xlim(-4.5, 4.5); plt.ylim(-4.5, 4.5); plt.title(title)

plt.figure(figsize=(12, 4))
panel(1, np.eye(2), 'start')
panel(2, S, 'after the shear S')
panel(3, R @ S, 'then the turn R')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

After both movements the grid is still a grid of equal parallelograms with the origin in place: the result is linear, so it is a matrix.

## Equations

A vector is first moved by $S$, then what comes out is moved by $R$:

$$v \mapsto Sv \mapsto R(Sv) \tag{1}$$

The **product** $RS$ is defined as the single matrix that does the same:

$$(RS)\,v = R(Sv) \quad\text{for every } v \tag{2}$$

The one written on the right acts first.

## Compute

Its columns are where the basis arrows end after both movements:

```python
first = R @ (S @ [1, 0])
second = R @ (S @ [0, 1])
C = np.column_stack([first, second])
print('R S =\n' + showm(C))
```

```text
R S =
[ 0  -1 ]
[ 1   1 ]
```

## Check

One step or two, any vector ends in the same place:

```python
rng = np.random.default_rng(5)
for i in range(100):
    v = rng.standard_normal(2)
    check(np.linalg.norm(C @ v - R @ (S @ v)) < 1e-12, 'C v = R (S v)')
print(showm(R @ S))
```

```text
[ 0  -1 ]
[ 1   1 ]
```

### Answer

Yes: $RS = \begin{bmatrix}0&-1\\1&1\end{bmatrix}$.

## Limits

The sizes must fit: what comes out of the first map must be something the second accepts. An $m\times n$ times an $n \times p$ is $m \times p$.

## Exercises

1. What is the product of two rotations by $30°$ and $60°$?
2. What is $P P$ for the projection of 2.6?

### Solutions

1. The rotation by $90°$.
2. $P$ itself.

## Summary

- A product of matrices is a composition of movements.
- $AB$: first $B$, then $A$.
- Its columns are where the basis arrows finish.
