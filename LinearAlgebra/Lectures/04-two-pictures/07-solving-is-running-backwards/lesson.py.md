# 4.7 Solving is running a movement backwards

**Question.** A movement has taken some point to $(1, 5)$. Which point was it?

**You need:** 3.6, 4.2. **You get:** the third view of a system, as a preimage.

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
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
A = np.array([[2, -1], [1, 1]])
b = np.array([1, 5])
x = np.linalg.solve(A, b)

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(np.eye(2), extent=4, color='#d0d0d0'); arrow(x, BLUE, label='x, unknown'); plt.axis('equal'); plt.xlim(-3, 6); plt.ylim(-1, 7); plt.legend(loc='lower right'); plt.title('before')
plt.subplot(1, 2, 2); transformed_grid(A, extent=4, color='#d0d0d0'); arrow(b, BLACK, label='b, seen'); plt.axis('equal'); plt.xlim(-3, 6); plt.ylim(-1, 7); plt.legend(loc='lower right'); plt.title('after A')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A x = b \quad\Longleftrightarrow\quad x = A^{-1}b \qquad (\det A \neq 0) \tag{1}$$

If $A$ is singular the movement has flattened the space: either nothing was sent to $b$, or a whole line or plane was.

## Compute

```python
print('x = ' + show(x, 4))
print('A^-1 b = ' + show(np.linalg.inv(A) @ b, 4))
```

```text
x = [2 3]
A^-1 b = [2 3]
```

The points that land inside a square of side 1 around $b$ form a parallelogram:

```python
q = np.array([[0.5, 1.5, 1.5, 0.5], [4.5, 4.5, 5.5, 5.5]])     # one corner in each column
p = np.linalg.inv(A) @ q
plt.figure()
plt.fill(q[0], q[1], color=ORANGE, alpha=0.6, label='square around b')
plt.fill(p[0], p[1], color=BLUE, alpha=0.6, label='where it came from')
arrow(x, BLUE); arrow(b, BLACK)
plt.grid(True); plt.axis('equal'); plt.xlim(-1, 4); plt.ylim(0, 6.5); plt.legend(loc='lower right')
plt.show()
```

![Figure 2](lesson.py_images/cell-007-1.png)

## Check

```python
for i in range(4):
    back = A @ p[:, i]
    check(np.abs(back - q[:, i]).max() < 1e-12, 'corner returns')
print('every corner returns to the square')
```

```text
every corner returns to the square
```

### Answer

The point $(2, 3)$.

## Limits

The size of the preimage compared with the target shows how errors in $b$ travel to $x$: here it shrinks, near singularity it grows enormously (4.8).

## Exercises

1. Which point goes to $(0, 0)$?
2. How large is the area of the parallelogram above?

### Solutions

1. The origin, since $A$ is invertible.
2. $1/\det A = 1/3$.

## Summary

- Solving $Ax = b$ asks which point was moved to $b$.
- Invertible: exactly one.
