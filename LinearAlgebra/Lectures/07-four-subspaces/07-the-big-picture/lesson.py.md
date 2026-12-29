# 7.7 The big picture: two spaces on each side, at right angles

**Question.** For $A = \begin{bmatrix}1&2\\2&4\end{bmatrix}$ and $x = (3,1)$: which part of $x$ does the work?

**You need:** 7.6, 1.5. **You get:** the whole action of a matrix in one picture.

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
```

```python
A = np.array([[1, 2], [2, 4]])
x, xr, xn = np.array([3, 1]), np.array([1, 2]), np.array([2, -1])
plt.figure(figsize=(11, 5))
plt.subplot(1, 2, 1)
plt.plot([-3, 3], [-6, 6], color=BLUE, linewidth=1, label='row space'); plt.plot([-4, 4], [2, -2], color=GRAY, linewidth=1, label='null space')
arrow(x, BLACK, label='x'); arrow(xr, BLUE, label='x_r'); arrow(xn, GRAY, label='x_n')
plt.grid(True); plt.axis('equal'); plt.xlim(-4, 5); plt.ylim(-3, 4); plt.legend(loc='upper left'); plt.title('input')
plt.subplot(1, 2, 2)
plt.plot([-3, 6], [-6, 12], color=ORANGE, linewidth=1, label='column space'); plt.plot([-6, 6], [3, -3], color=GRAY, linewidth=1, label='left null space')
arrow(A @ x, BLACK, label='A x = A x_r')
plt.grid(True); plt.axis('equal'); plt.xlim(-4, 8); plt.ylim(-3, 11); plt.legend(loc='upper left'); plt.title('output')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

On each side the two subspaces are **orthogonal and fill the space**:

$$N(A) \perp C(A^\mathsf{T}), \qquad N(A^\mathsf{T}) \perp C(A) \tag{1}$$

because $Ax = 0$ says that $x$ is at right angles to every row. So every $x$ splits as $x_r + x_n$, and

$$Ax = Ax_r \tag{2}$$

Between row space and column space the map is one to one.

## Compute

```python
u = np.array([1, 2])
part = (x @ u) / (u @ u) * u
rest = x - part
print(f'x_r = {show(part, 2)}, x_n = {show(rest, 2)}')
print(f'A x = {show(A @ x, 0)}, A x_r = {show(A @ part, 0)}')
```

```text
x_r = [1 2], x_n = [2 -1]
A x = [5 10], A x_r = [5 10]
```

## Check

```python
check(part @ rest == 0, 'at right angles')
check(np.linalg.norm(A @ rest) == 0, 'x_n is sent to zero')
check(np.array_equal(part, xr) and np.array_equal(A @ x, [5, 10]), 'the numbers of the figure')
```

### Answer

Only $x_r = (1,2)$, the part in the row space. $x_n = (2,-1)$ is lost.

## Limits

Orthogonality is what makes the split unique and natural; with another inner product the picture tilts (9.8).

## Exercises

1. Which solution of $Ax = (5,10)$ is shortest?
2. Can a non-zero vector be in both the row space and the null space?

### Solutions

1. $x_r = (1,2)$: any other adds a perpendicular piece.
2. No: it would be at right angles to itself.

## Summary

- Input: row space ⊥ null space. Output: column space ⊥ left null space.
- $A$ carries the row space onto the column space and kills the rest.
