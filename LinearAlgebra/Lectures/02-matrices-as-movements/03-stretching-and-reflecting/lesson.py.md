# 2.3 Stretching and reflecting

**Question.** A mirror lies along the line $y = x/2$. Where is the image of the point $(5, 0)$?

**You need:** 2.1. **You get:** the matrices of stretches and mirrors, and what orientation is.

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
fx = np.array([0, 1, 1, 0.4, 0.4, 0.8, 0.8, 0.4, 0.4, 0])
fy = np.array([0, 0, 0.3, 0.3, 0.7, 0.7, 1, 1, 1.6, 1.6])

def shape(M, color):
    x, y = np.asarray(M) @ np.array([fx, fy])
    plt.fill(x, y, color=color, alpha=0.5)

stretch = np.array([[2, 0], [0, 0.5]])
swap = np.array([[0, 1], [1, 0]])

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); shape(np.eye(2), GRAY); shape(stretch, BLUE); plt.axis('equal'); plt.grid(True); plt.title('stretch')
plt.subplot(1, 2, 2); shape(np.eye(2), GRAY); shape(swap, ORANGE); plt.plot([-0.2, 2], [-0.2, 2], '--', color=BLACK, linewidth=1); plt.axis('equal'); plt.grid(True); plt.title('mirror on y = x')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The grey letter is before, the coloured one after. The mirrored letter cannot be turned back into the grey one by sliding and rotating it in the plane: its **orientation** has changed.

## Equations

A stretch by $s$ along $x$ and $t$ along $y$:

$$\begin{bmatrix} s & 0 \\ 0 & t \end{bmatrix} \tag{1}$$

A mirror on the line at angle $\theta$ keeps the direction $u = (\cos\theta, \sin\theta)$ and reverses the one at right angles. Following the two basis arrows gives

$$R_\theta = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix} \tag{2}$$

## Compute

```python
theta = np.arctan(0.5)
mirror = np.array([[np.cos(2 * theta), np.sin(2 * theta)], [np.sin(2 * theta), -np.cos(2 * theta)]])
p = np.array([5, 0])
image = mirror @ p
print(showm(mirror))
print('image of (5, 0): ' + show(image, 4))

plt.figure()
plt.plot([-2, 6], [-1, 3], '--', color=BLACK, linewidth=1, label='mirror')
arrow(p, GRAY, '(5, 0)')
arrow(image, BLUE, 'image')
plt.plot([p[0], image[0]], [p[1], image[1]], ':', color=GRAY, linewidth=1)
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
[ 0.6   0.8 ]
[ 0.8  -0.6 ]
image of (5, 0): [3 4]
```

## Check

A mirror keeps lengths, leaves its own line alone, and done twice gives the start:

```python
print(f'lengths {num(np.linalg.norm(p))} and {num(np.linalg.norm(image))}')
print('on the mirror: ' + show(mirror @ [2, 1], 4))
print(showm(mirror @ mirror))
check(abs(image[0] - 3) < 1e-12 and abs(image[1] - 4) < 1e-12, '(3, 4)')
print(f'determinants: stretch {num(np.linalg.det(stretch), 2)}, mirror {num(np.linalg.det(mirror), 2)}')
```

```text
lengths 5 and 5
on the mirror: [2 1]
[ 1  0 ]
[ 0  1 ]
determinants: stretch 1, mirror -1
```

### Answer

At $(3, 4)$.

## Limits

This mirror passes through the origin. A mirror elsewhere moves the origin and needs the construction of 2.9.

## Exercises

1. Which matrix mirrors on the $x$ axis?
2. What does $\begin{bmatrix}-1&0\\0&-1\end{bmatrix}$ do? Is it a mirror?

### Solutions

1. $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$, formula (2) with $\theta = 0$.
2. A half turn. It keeps orientation, so it is not a mirror.

## Summary

- A diagonal matrix stretches along the axes.
- A mirror keeps one direction and reverses the perpendicular one.
- Mirrors flip orientation; the determinant says so with a minus sign (11.2).
