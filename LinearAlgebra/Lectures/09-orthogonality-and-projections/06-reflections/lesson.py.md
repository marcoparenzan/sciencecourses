# 9.6 Reflections

**Question.** Which mirror sends $(3,4)$ onto the $x$ axis?

**You need:** 9.5, 2.3. **You get:** reflections built from projections.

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
```

```python
v, target = np.array([3, 4]), np.array([5, 0])
d = v - target
u = d / np.linalg.norm(d)
plt.figure()
plt.plot([-2 * u[1], 6 * u[1]], [2 * u[0], -6 * u[0]], '--', color=BLACK, linewidth=1, label='mirror')
arrow(v, BLUE, label='v'); arrow(target, ORANGE, label='H v')
arrow(2 * u, GRAY, label='normal u')
plt.grid(True); plt.axis('equal'); plt.xlim(-3, 7); plt.ylim(-4, 5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For a unit normal $u$, subtract twice the projection onto it:

$$H = I - 2uu^\mathsf{T} \tag{1}$$

$H$ is symmetric and orthogonal, and $H^2 = I$. To send $v$ to $w$ of the same length, take $u$ along $v - w$.

## Compute

```python
H = np.eye(2) - 2 * np.outer(u, u)
print(showm(H))
print('H v = ' + show(H @ v, 4))
```

```text
[ 0.6   0.8 ]
[ 0.8  -0.6 ]
H v = [5 0]
```

## Check

```python
print(showm(H @ H) + f'\ndet {num(np.linalg.det(H), 2)}')
check(np.linalg.norm(H @ v - target) < 1e-12, 'sends v to (5, 0)')
check(abs(np.linalg.det(H) + 1) < 1e-12, 'a mirror')
```

```text
[ 1  0 ]
[ 0  1 ]
det -1
```

### Answer

The mirror with normal along $v - (5,0) = (-2,4)$, the line $y = x/2$.

## Limits

The mirror preserves length, so $v$ can only be sent to vectors of length 5.

## Exercises

1. What does $H$ do to vectors at right angles to $u$?
2. What are its eigenvalues in $\mathbb{R}^n$?

### Solutions

1. Nothing.
2. $-1$ once, and $1$ with multiplicity $n-1$.

## Summary

- $H = I - 2uu^\mathsf{T}$.
- Used to zero entries of a column (10.5).
