# 3.9 Block multiplication

**Question.** Two rigid movements of the plane, each a rotation $R$ and a shift $t$. What are the rotation and the shift of the two in a row?

**You need:** 2.9, 3.2. **You get:** multiplication of matrices made of blocks.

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
def rigid(deg, tx, ty):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t), tx], [np.sin(t), np.cos(t), ty], [0, 0, 1]])

first, second = rigid(30, 3, 0), rigid(60, 0, 2)
both = second @ first
flag_points = np.array([[0, 0, 1], [0, 1.2, 1], [0.8, 0.9, 1], [0, 0.6, 1]])

def flag(M, color, label):
    p = flag_points @ M.T
    plt.plot(p[:, 0], p[:, 1], color=color, linewidth=2, label=label)

plt.figure()
flag(np.eye(3), GRAY, 'start')
flag(first, BLUE, 'after the first')
flag(both, ORANGE, 'after both')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left'); plt.xlim(-3, 5); plt.ylim(-0.5, 7)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Matrices cut into blocks of fitting sizes multiply block by block, keeping the order inside each product:

$$\begin{bmatrix}R_2 & t_2\\0 & 1\end{bmatrix}\begin{bmatrix}R_1 & t_1\\0 & 1\end{bmatrix} = \begin{bmatrix}R_2R_1 & R_2t_1 + t_2\\0&1\end{bmatrix} \tag{1}$$

The rotations compose; the first shift is turned by the second rotation before the second shift is added.

## Compute

```python
def block(M):
    return M[:2, :2]

def shift(M):
    return M[:2, 2]

R = block(second) @ block(first)
t = block(second) @ shift(first) + shift(second)
print('R2 R1 =\n' + showm(R))
print('R2 t1 + t2 = ' + show(t, 4))
print('full product:\n' + showm(both))
```

```text
R2 R1 =
[ 0  -1 ]
[ 1   0 ]
R2 t1 + t2 = [1.5 4.5981]
full product:
[ 0  -1     1.5 ]
[ 1   0  4.5981 ]
[ 0   0       1 ]
```

## Check

```python
check(np.max(np.abs(block(both) - R)) < 1e-12, 'rotation block')
check(np.linalg.norm(shift(both) - t) < 1e-12, 'shift block')
print('blocks agree')
```

```text
blocks agree
```

### Answer

The rotation is $R_2R_1$ (here $90°$), the shift $R_2t_1 + t_2$.

## Limits

Block sizes must match where they meet, and blocks do not commute even when they are square.

## Exercises

1. What is the square of $\begin{bmatrix}I & B\\0 & I\end{bmatrix}$?
2. What is its inverse?

### Solutions

1. $\begin{bmatrix}I & 2B\\0&I\end{bmatrix}$.
2. $\begin{bmatrix}I & -B\\0&I\end{bmatrix}$.

## Summary

- Blocks multiply like numbers, in order.
- Large structured problems are solved by blocks; computers also use blocks for speed.
