# 12.5 A complex number is a 2×2 matrix

**Question.** Which matrix is $2+i$, and what is its determinant?

**You need:** 12.3, 11.1. **You get:** complex arithmetic inside matrix arithmetic.

## The picture

The columns are where $1$ and $i$ go.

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
def M(z):
    return np.array([[z.real, -z.imag], [z.imag, z.real]])

a = 2 + 1j
plt.figure(figsize=(6, 6))
transformed_grid(M(a), 3)
arrow(M(a)[:, 0], BLUE, label='1 goes to 2+i'); arrow(M(a)[:, 1], ORANGE, label='i goes to -1+2i')
plt.axis('equal'); plt.xlim(-4, 4); plt.ylim(-4, 4); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$M(a+bi) = \begin{bmatrix}a&-b\\b&a\end{bmatrix} = aI + bJ \tag{1}$$

Sum and product agree with those of numbers:

$$M(z+w) = M(z) + M(w), \qquad M(zw) = M(z)M(w) \tag{2}$$

Also $\det M(z) = |z|^2$ and $M(\bar z) = M(z)^\mathsf{T}$.

## Compute

```python
b = 1 - 3j
print('M(a) =\n' + showm(M(a)))
print('M(a) M(b) =\n' + showm(M(a) @ M(b)))
print(f'a b = {cx(a * b)}, det M(a) = {num(np.linalg.det(M(a)))}')
```

```text
M(a) =
[ 2  -1 ]
[ 1   2 ]
M(a) M(b) =
[  5  5 ]
[ -5  5 ]
a b = 5-5i, det M(a) = 5
```

## Check

```python
check(np.abs(M(a) @ M(b) - M(a * b)).max() < 1e-12, 'product')
check(abs(np.linalg.det(M(a)) - 5) < 1e-12, 'determinant is |a|^2')
check(np.array_equal(M(a).T, M(a.conjugate())), 'transpose is conjugate')
print('the matrices behave as the numbers')
```

```text
the matrices behave as the numbers
```

### Answer

$\begin{bmatrix}2&-1\\1&2\end{bmatrix}$, with determinant $5 = |2+i|^2$.

## Limits

Only matrices of the shape (1) are numbers. A general $2\times2$ matrix also shears and mirrors.

## Exercises

1. $M(i)$?
2. Why do $M(z)$ and $M(w)$ commute?

### Solutions

1. $J$.
2. Because $zw = wz$.

## Summary

- Complex numbers are the turn-and-stretch matrices.
- Determinant is squared modulus; transpose is conjugate.
