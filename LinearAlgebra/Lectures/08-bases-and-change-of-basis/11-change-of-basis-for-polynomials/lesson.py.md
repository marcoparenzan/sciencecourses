# 8.11 Change of basis for polynomials

**Question.** Write $p(x) = 2 - 3x + x^2$ in powers of $(x - 1)$.

**You need:** 6.7 for the idea that polynomials are vectors, 8.2. **You get:** change of basis where the vectors are not arrows.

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
x = np.linspace(-0.5, 3, 200)
plt.figure(figsize=(9, 4.2))
plt.subplot(1, 2, 1)
plt.plot(x, 0 * x + 1, color=BLUE, label='1'); plt.plot(x, x, color=ORANGE, label='x'); plt.plot(x, x**2, color='#1b9e5a', label='x^2')
plt.grid(True); plt.legend(loc='upper left'); plt.title('first basis')
plt.subplot(1, 2, 2)
plt.plot(x, 0 * x + 1, color=BLUE, label='1'); plt.plot(x, x - 1, color=ORANGE, label='x - 1'); plt.plot(x, (x - 1)**2, color='#1b9e5a', label='(x - 1)^2')
plt.grid(True); plt.legend(loc='upper left'); plt.title('second basis')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The "arrows" of these bases are functions.

## Equations

The polynomials of degree at most 2 form a space of dimension 3. In the basis $1, x, x^2$ our $p$ has coordinates $(2, -3, 1)$. The columns of $P$ are the new basis written in the old one:

$$1 = (1,0,0), \quad x - 1 = (-1, 1, 0), \quad (x-1)^2 = (1, -2, 1) \tag{1}$$

The new coordinates are $P^{-1}(2,-3,1)$.

## Compute

```python
P = np.column_stack([[1, 0, 0], [-1, 1, 0], [1, -2, 1]])
old = np.array([2, -3, 1])
c = np.linalg.solve(P, old)
print('P =\n' + showm(P))
print('coordinates in powers of (x - 1): ' + show(c, 2))
```

```text
P =
[ 1  -1   1 ]
[ 0   1  -2 ]
[ 0   0   1 ]
coordinates in powers of (x - 1): [0 -1 1]
```

## Check

The two expressions must agree at every $x$:

```python
first = old[0] + old[1] * x + old[2] * x**2
second = c[0] + c[1] * (x - 1) + c[2] * (x - 1)**2
gap = np.abs(first - second).max()
mantissa, exponent = f'{gap:.2E}'.split('E')
print(f"largest difference: {mantissa.rstrip('0').rstrip('.')}E{int(exponent):+d}")
check(gap < 1e-12, 'same polynomial')
check(np.linalg.norm(c - [0, -1, 1]) < 1e-12, '(0, -1, 1)')
```

```text
largest difference: 1.33E-15
```

### Answer

$p(x) = -(x-1) + (x-1)^2$.

## Limits

The powers $1, x, x^2, \dots$ of high degree look alike on an interval: a poor basis for computing. Orthogonal polynomials are much better (10.9).

## Exercises

1. Why is the first coordinate zero?
2. What are the coordinates of $x^2$ in the second basis?

### Solutions

1. Because $p(1) = 0$.
2. $x^2 = 1 + 2(x-1) + (x-1)^2$: $(1, 2, 1)$.

## Summary

- Polynomials are vectors; a basis gives them coordinates.
- The same $P^{-1}$ rule changes them.
