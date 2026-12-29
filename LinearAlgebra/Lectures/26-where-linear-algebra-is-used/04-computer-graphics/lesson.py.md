# 26.4 Computer graphics and games

**Question.** How does one matrix turn a shape about a point that is not the origin?

**You need:** 2.3, 3.1, 8.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Move, turn, scale a shape | homogeneous matrices | composition (3.1) |
| Camera and perspective | 4×4 projection matrix | division by the last coordinate |
| 3D orientation of objects | rotation matrix | axis and angle (15.10) |
| Skeletons and hierarchies | product along the chain | change of basis (8.6) |
| Lighting | dot products with the normal | projection (9.3) |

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
def shift(x, y):
    return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]])

def turn(a):
    return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])

M = shift(2, 1) @ turn(np.pi / 2) @ shift(-2, -1)
shape = np.array([[2, 1, 1], [3, 1, 1], [3, 1.5, 1], [2, 1.5, 1]]).T
moved = M @ shape
plt.figure(figsize=(6, 6))
plt.fill(shape[0], shape[1], color=BLUE, alpha=0.3, label='before')
plt.fill(moved[0], moved[1], color=ORANGE, alpha=0.3, label='after')
plt.plot([2], [1], 'o', color=BLACK, label='centre of the turn')
plt.axis('equal'); plt.xlim(0, 4); plt.ylim(0, 3); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Add a coordinate equal to 1: translations become matrices.

$$\begin{bmatrix}x'\\y'\\1\end{bmatrix} = T_{c}\,R_\theta\,T_{-c}\begin{bmatrix}x\\y\\1\end{bmatrix} \tag{1}$$

Read from the right: bring the centre to the origin, turn, put it back.

## Compute

```python
print('M =\n' + showm(M))
print(f'(3, 1) goes to {show((M @ np.array([3, 1, 1]))[:2], 2)}')
```

```text
M =
[ 0  -1   3 ]
[ 1   0  -1 ]
[ 0   0   1 ]
(3, 1) goes to [2 2]
```

## Check

```python
p1 = M @ np.array([3, 1, 1])
c = M @ np.array([2, 1, 1])
check(abs(p1[0] - 2) < 1e-9 and abs(p1[1] - 2) < 1e-9 and abs(c[0] - 2) < 1e-9 and abs(c[1] - 1) < 1e-9, 'centre fixed')
print('one matrix for the whole movement')
```

```text
one matrix for the whole movement
```

### Answer

By composing three matrices: translate to the origin, rotate, translate back.

## Limits

Bending a shape is not linear: it is approximated by many small pieces, each with its own matrix.
