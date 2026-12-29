# 2.5 Shears

**Question.** To make an italic letter, a program slides each point to the right by a quarter of its height. Where does the point $(0, 4)$ go, and does the letter get bigger?

**You need:** 2.1. **You get:** the movement that slides layers, the heart of elimination (5.2).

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
hx = np.array([0, 0.6, 0.6, 2, 2, 2.6, 2.6, 2, 2, 0.6, 0.6, 0])
hy = np.array([0, 0, 1.7, 1.7, 0, 0, 4, 4, 2.3, 2.3, 4, 4])
S = np.array([[1, 0.25], [0, 1]])
sx, sy = S @ np.array([hx, hy])

plt.figure()
plt.fill(hx, hy, color=GRAY, alpha=0.4, label='upright')
plt.fill(sx, sy, color=BLUE, alpha=0.5, label='italic')
arrow([1, 0], BLACK, start=(0, 4))
plt.axis('equal'); plt.grid(True); plt.xlim(-1, 5); plt.ylim(-0.5, 4.8); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The bottom stays; the higher a point, the further it slides. Think of a deck of cards pushed sideways.

## Equations

$$S = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}, \qquad S\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix} x + k y \\ y \end{bmatrix} \tag{1}$$

Every horizontal layer moves as a whole, so **areas do not change**. The shear is undone by the opposite one:

$$\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1 & -k \\ 0 & 1 \end{bmatrix} \tag{2}$$

## Compute

```python
print('(0, 4) goes to ' + show(S @ [0, 4], 2))

def area(x, y):
    s = 0.0
    for i in range(len(x)):
        k = (i + 1) % len(x)
        s += x[i] * y[k] - x[k] * y[i]
    return s / 2

print(f'area before {num(area(hx, hy))}, after {num(area(sx, sy))}')
```

```text
(0, 4) goes to [1 4]
area before 5.64, after 5.64
```

## Check

```python
back = np.array([[1, -0.25], [0, 1]])
print(showm(back @ S))
print(f'det = {num(np.linalg.det(S))}')
check(abs(area(hx, hy) - area(sx, sy)) < 1e-12, 'areas agree')
```

```text
[ 1  0 ]
[ 0  1 ]
det = 1
```

### Answer

To $(1, 4)$. The letter leans but its area is the same.

## Limits

A shear keeps area but not lengths or angles: the upright strokes of the letter become longer than before.

## Exercises

1. Write the shear that slides upwards by twice the distance from the $y$ axis.
2. Where does $(1, 1)$ go under it?

### Solutions

1. $\begin{bmatrix}1&0\\2&1\end{bmatrix}$.
2. $(1, 3)$.

## Summary

- A shear slides parallel layers in proportion to their distance from a fixed line.
- Area and orientation are kept.
- Its inverse slides back.
