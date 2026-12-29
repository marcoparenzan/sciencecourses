# 2.1 Read the columns: where the basis arrows land

**Question.** A movement of the plane sends the arrow one step to the right to $(2, 1)$, and the arrow one step up to $(-1, 1)$. Where does it send the point $(2, 3)$?

**You need:** adding arrows and scaling them (1.2), linear combinations (1.3). **You get:** how to read a matrix as a picture: each column is the place where a basis arrow lands.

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
A = np.array([[2, -1],
              [1,  1]])
e1, e2 = np.array([1, 0]), np.array([0, 1])

plt.figure(figsize=(9, 4.2))
plt.subplot(1, 2, 1)
transformed_grid(np.eye(2))
arrow(e1, BLUE); arrow(e2, ORANGE)
plt.axis('equal'); plt.xlim(-4, 5); plt.ylim(-4, 5); plt.title('before')

plt.subplot(1, 2, 2)
transformed_grid(A)
arrow(A @ e1, BLUE); arrow(A @ e2, ORANGE)
plt.axis('equal'); plt.xlim(-4, 5); plt.ylim(-4, 5); plt.title('after')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Blue is the step to the right, orange the step up. After the movement the squares of the grid have become parallelograms, all equal to the one spanned by the blue and orange arrows.

| Symbol | Meaning |
|---|---|
| $e_1, e_2$ | the basis arrows $(1,0)$ and $(0,1)$ |
| $A$ | the matrix of the movement |
| $Av$ | the arrow where $v$ lands |

## Equations

Every arrow is a number of steps to the right and a number of steps up:

$$v = x\,e_1 + y\,e_2 \tag{1}$$

The movement is **linear**: it keeps sums and multiples. So the recipe (1) survives it, with the basis arrows replaced by their images:

$$Av = x\,(Ae_1) + y\,(Ae_2) \tag{2}$$

Two arrows, $Ae_1$ and $Ae_2$, therefore tell everything. Written side by side they are the matrix:

$$A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \qquad Ae_1 = \begin{bmatrix}2\\1\end{bmatrix}, \quad Ae_2 = \begin{bmatrix}-1\\1\end{bmatrix} \tag{3}$$

**The first column is where $e_1$ lands, the second where $e_2$ lands.**

## Compute

Walk 2 steps along the blue image and then 3 along the orange one:

```python
a1, a2 = A[:, 0], A[:, 1]
along, up = 2 * a1, 3 * a2

plt.figure()
transformed_grid(A, extent=4, color='#d0d0d0')
arrow(along, BLUE, '2 A e1')
arrow(up, ORANGE, '3 A e2', start=along)
arrow(A @ [2, 3], BLACK, 'A (2, 3)')
plt.axis('equal'); plt.xlim(-3, 6); plt.ylim(-1, 7); plt.legend(loc='upper left')
plt.show()

print('A =\n' + showm(A))
print('A (2, 3) = ' + show(A @ [2, 3], 2))
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
A =
[ 2  -1 ]
[ 1   1 ]
A (2, 3) = [1 5]
```

The black arrow ends on a crossing of the moved grid: 2 lines along blue, 3 along orange. The address of the point did not change, the grid did.

## Check

The rule for a matrix times a vector, rows by columns, gives the same numbers:

```python
print(f'first:  {A[0, 0] * 2 + A[0, 1] * 3}')
print(f'second: {A[1, 0] * 2 + A[1, 1] * 3}')
check(np.array_equal(A @ [2, 3], [1, 5]), 'A (2, 3) = (1, 5)')
```

```text
first:  1
second: 5
```

### Answer

The point $(2, 3)$ goes to $(1, 5)$: two of the first column plus three of the second.

## Limits

This reading works for **linear** movements only: the origin stays where it is and grid lines stay straight and evenly spaced. A translation moves the origin, so no 2×2 matrix does it (2.9).

## Exercises

1. Write the matrix that sends $e_1$ to $(0, 1)$ and $e_2$ to $(-1, 0)$. What movement is it?
2. A movement sends $e_1$ to $(1, 0)$ and $e_2$ to $(1, 1)$. Where does $(0, 2)$ go?
3. A matrix has two equal columns. What happens to the grid?

### Solutions

1. $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$: a turn of 90 degrees, counterclockwise.
2. $0\cdot(1,0) + 2\cdot(1,1) = (2, 2)$.
3. Both basis arrows land on the same arrow, so the whole plane is flattened onto one line (or onto the origin, if the column is zero).

## Summary

- A matrix is a movement of space.
- Its columns are the images of the basis arrows.
- $Av$ is the combination of the columns with the numbers in $v$ as weights.
