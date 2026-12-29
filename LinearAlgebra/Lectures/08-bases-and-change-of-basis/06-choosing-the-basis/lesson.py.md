# 8.6 Choosing the basis that makes a map simple

**Question.** What does $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ really do to the plane?

**You need:** 8.5. **You get:** the preview of eigenvectors.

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
def eigen_text(A):
    """The eigenvalues of a matrix that has real ones, the largest first."""
    values = sorted(np.linalg.eigvals(A).real, reverse=True)
    return '[' + ', '.join(f'{num(v)}+0j' for v in values) + ']'
```

```python
A = np.array([[2, 1], [1, 2]])
t = np.linspace(0, 2 * np.pi, 200)
cx, cy = np.cos(t), np.sin(t)

plt.figure()
plt.plot(cx, cy, color=GRAY, linewidth=1.5, label='circle')
plt.plot(2 * cx + cy, cx + 2 * cy, color=BLACK, linewidth=1.5, label='its image')
h = np.sqrt(0.5)
arrow((h, h), BLUE); arrow((3 * h, 3 * h), BLUE, width=1)
arrow((h, -h), ORANGE); arrow(A @ [h, -h], ORANGE, width=4)
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The circle becomes an ellipse. Its long axis lies along $(1,1)$, its short one along $(1,-1)$, and arrows in those two directions do not turn.

## Equations

$$A\begin{bmatrix}1\\1\end{bmatrix} = 3\begin{bmatrix}1\\1\end{bmatrix}, \qquad A\begin{bmatrix}1\\-1\end{bmatrix} = 1\begin{bmatrix}1\\-1\end{bmatrix} \tag{1}$$

Take these two arrows as the basis $B$. Then

$$B^{-1}AB = \begin{bmatrix}3&0\\0&1\end{bmatrix} \tag{2}$$

The map is a stretch by 3 along one diagonal, and nothing along the other.

## Compute

```python
B = np.array([[1, 1], [1, -1]])
D = np.linalg.inv(B) @ (A @ B)
print(showm(D))
```

```text
[ 3  0 ]
[ 0  1 ]
```

A basis chosen at random gives no such simplicity:

```python
other = np.array([[1, 2], [0, 1]])
print(showm(np.linalg.inv(other) @ (A @ other)))
```

```text
[ 0  -3 ]
[ 1   4 ]
```

## Check

```python
check(np.abs(D - np.diag([3, 1])).max() < 1e-12, 'diag(3, 1)')
print('eigenvalues: ' + eigen_text(A))
```

```text
eigenvalues: [3+0j, 1+0j]
```

### Answer

It stretches the direction $(1,1)$ three times and leaves $(1,-1)$ alone.

## Limits

Here we guessed the directions. Part 13 finds them for any matrix; some matrices have complex ones (13.5).

## Exercises

1. What does $A$ do to $(2, 0) = (1,1) + (1,-1)$?
2. What is $A^{10}$ in the basis $B$?

### Solutions

1. $3(1,1) + (1,-1) = (4, 2)$.
2. $\operatorname{diag}(3^{10}, 1)$.

## Summary

- Directions that do not turn make the best basis.
- In that basis the map only stretches.
