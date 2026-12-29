# 5.9 Banded and sparse matrices

**Question.** A matrix of size 100000 with three diagonals: can a small computer solve it?

**You need:** 5.6, 5.8. **You get:** what structure saves.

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
```

```python
n = 12
A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
U = A.copy()
for k in range(n - 1):
    m = U[k + 1, k] / U[k, k]
    U[k + 1, k:] = U[k + 1, k:] - m * U[k, k:]

def pattern(M):
    return (np.abs(M) > 1e-12).astype(float)

plt.figure(figsize=(12, 4))
for k, M, title, limits in ((1, A, 'A', {}), (2, U, 'U: still a band', {}), (3, np.linalg.inv(A), 'the inverse: full', {'vmin': 0, 'vmax': 1})):
    plt.subplot(1, 3, k)
    plt.imshow(pattern(M), extent=(0, n, 0, n), interpolation='nearest', aspect='auto', **limits)
    plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For a tridiagonal matrix each step touches one row and two numbers: the cost is about $3n$ instead of $n^3/3$, and $3n$ numbers of memory instead of $n^2$.

## Compute

The equations $-x_{i-1} + 2x_i - x_{i+1} = 1$, with zero at both ends, for 100000 unknowns:

```python
def tridiagonal(size):
    d, r = [2.0] * size, [1.0] * size
    for i in range(1, size):
        m = -1 / d[i - 1]
        d[i] -= m * -1
        r[i] -= m * r[i - 1]
    x = [0.0] * size
    x[size - 1] = r[size - 1] / d[size - 1]
    for i in range(size - 2, -1, -1):
        x[i] = (r[i] + x[i + 1]) / d[i]
    return x

big = tridiagonal(100000)
print(f'x[0] = {big[0]:.0f}, x in the middle = {big[49999]:.0f}')
```

```text
x[0] = 50000, x in the middle = 1250025000
```

## Check

The exact solution is $x_i = i\,(n+1-i)/2$:

```python
small = tridiagonal(100)
for i in range(1, 101):
    check(abs(small[i - 1] - i * (101.0 - i) / 2) < 1e-8, 'formula')
print(f'x[0] = {num(small[0])}, x[49] = {num(small[49])}')
```

```text
x[0] = 50, x[49] = 1275
```

### Answer

Yes, at once: a few hundred thousand operations.

## Limits

A general sparse matrix can **fill in** during elimination. Reordering the unknowns reduces it; very large problems use iterations (20.5).

## Exercises

1. Why must one never form the inverse of a sparse matrix?
2. How many non-zeros has the 100000 matrix?

### Solutions

1. It is usually full.
2. $3n - 2 = 299998$.

## Summary

- Banded matrices are solved in linear time.
- The factors stay sparse; the inverse does not.
