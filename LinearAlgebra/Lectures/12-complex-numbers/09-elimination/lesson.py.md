# 12.9 Elimination with complex numbers

**Question.** Solve $x + iy = 2$, $ix + y = 0$.

**You need:** 5.1, 12.4. **You get:** the same methods over complex numbers.

## The picture

The unknowns are two points of the plane; the matrix (1) is a turn mixed into each equation.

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
def cx(z, digits=4):
    """A complex number as a+bi, or a list of them, with at most this many decimals."""
    if np.ndim(z) > 0:
        return '[' + '  '.join(cx(v, digits) for v in np.asarray(z).flatten()) + ']'
    z = complex(z)
    re, im = num(z.real, digits), num(z.imag, digits)
    if im == '0':
        return re
    unit = 'i' if im == '1' else '-i' if im == '-1' else im + 'i'
    return unit if re == '0' else re + ('' if unit.startswith('-') else '+') + unit
```

```python
A = np.array([[1, 1j], [1j, 1]])
b = np.array([2, 0])
x = np.linalg.solve(A, b)
plt.figure(figsize=(6, 6))
for value, color, label in ((x[0], BLUE, 'x'), (x[1], ORANGE, 'y'), (1j * x[1], '#1b9e5a', 'i y')):
    arrow((value.real, value.imag), color, label=label)
plt.axis('equal'); plt.xlim(-1.5, 2.5); plt.ylim(-2, 2); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\begin{bmatrix}1&i\\i&1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}2\\0\end{bmatrix} \tag{1}$$

Subtract $i$ times row 1 from row 2: the second pivot is $1 - i\cdot i = 2$ and the right side $-2i$. So $y = -i$ and $x = 2 - iy = 1$.

## Compute

```python
print(f'x, y = {cx(x)}')
real = np.array([[1, 0, 0, -1], [0, 1, 1, 0], [0, -1, 1, 0], [1, 0, 0, 1]])
print(f'as four real unknowns: {show(np.linalg.solve(real, [2, 0, 0, 0]), 4)}')
```

```text
x, y = [1  -i]
as four real unknowns: [1 0 0 -1]
```

## Check

```python
residual = A @ x - b
check(np.linalg.norm(residual) < 1e-12, 'A x = b')
check(abs(x[0] - 1) < 1e-12 and abs(x[1] + 1j) < 1e-12, 'x = 1, y = -i')
print('solved')
```

```text
solved
```

### Answer

$x = 1$, $y = -i$.

## Limits

A complex system of size $n$ is a real one of size $2n$ with a special block shape.

## Exercises

1. The determinant of the matrix?
2. Is $\begin{bmatrix}1&i\\i&-1\end{bmatrix}$ invertible?

### Solutions

1. $2$.
2. No: the determinant is $-1 - i^2 = 0$.

## Summary

- Elimination, pivots and determinants work unchanged.
- The real form doubles the size.
