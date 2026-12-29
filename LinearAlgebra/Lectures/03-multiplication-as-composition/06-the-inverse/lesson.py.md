# 3.6 The inverse: undoing a movement

**Question.** The matrix $\begin{bmatrix}2&-1\\1&1\end{bmatrix}$ has moved the plane. Which matrix puts every point back?

**You need:** 3.5. **You get:** the inverse as the movement run backwards.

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
A = np.array([[2, -1], [1, 1]])
Ai = np.linalg.inv(A)

def panel(k, M, title):
    plt.subplot(1, 3, k)
    transformed_grid(M, extent=2)
    arrow(M[:, 0], BLUE); arrow(M[:, 1], ORANGE)
    plt.axis('equal'); plt.xlim(-4.5, 4.5); plt.ylim(-4.5, 4.5); plt.title(title)

plt.figure(figsize=(12, 4))
panel(1, np.eye(2), 'start')
panel(2, A, 'after A')
panel(3, Ai @ A, 'after A, then the inverse')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$A^{-1}$ is the matrix with

$$A^{-1}A = I, \qquad AA^{-1} = I \tag{1}$$

For a $2\times 2$ matrix, when $ad - bc \neq 0$:

$$\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix} \tag{2}$$

To undo two movements, undo the last one first:

$$(AB)^{-1} = B^{-1}A^{-1} \tag{3}$$

## Compute

```python
print('A^-1 =\n' + showm(Ai))
print(f'ad - bc = {num(np.linalg.det(A))}')
B = np.array([[1, 1], [0, 1]])
print('(AB)^-1 =\n' + showm(np.linalg.inv(A @ B)))
print('B^-1 A^-1 =\n' + showm(np.linalg.inv(B) @ Ai))
```

```text
A^-1 =
[  0.3333  0.3333 ]
[ -0.3333  0.6667 ]
ad - bc = 3
(AB)^-1 =
[  0.6667  -0.3333 ]
[ -0.3333   0.6667 ]
B^-1 A^-1 =
[  0.6667  -0.3333 ]
[ -0.3333   0.6667 ]
```

## Check

```python
left, right = Ai @ A, A @ Ai
print(showm(left))
check(np.max(np.abs(left - right)) < 1e-12, 'both sides')
check(np.max(np.abs(np.linalg.inv(A @ B) - np.linalg.inv(B) @ Ai)) < 1e-12, 'reverse order')
```

```text
[ 1  0 ]
[ 0  1 ]
```

### Answer

$A^{-1} = \tfrac13\begin{bmatrix}1&1\\-1&2\end{bmatrix}$.

## Limits

Only square matrices can have an inverse on both sides, and not all of them do (3.7). To solve a system do not compute the inverse: eliminate (5.3). It is cheaper and more accurate.

## Exercises

1. What is the inverse of a rotation by $\theta$?
2. And of a mirror?

### Solutions

1. The rotation by $-\theta$.
2. The mirror itself.

## Summary

- The inverse runs the movement backwards.
- Undoing a sequence goes in reverse order.
