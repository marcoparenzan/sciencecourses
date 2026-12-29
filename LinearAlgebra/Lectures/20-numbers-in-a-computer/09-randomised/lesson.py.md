# 20.9 Randomised methods

**Question.** Can random vectors find the main directions of a large matrix?

**You need:** 17.5, 6.4. **You get:** the randomised SVD.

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
```

```python
rng = np.random.default_rng(14)
m, n, r = 120, 80, 5
L = rng.standard_normal((m, r))
W = rng.standard_normal((r, n))
A = L @ W + 0.01 * rng.standard_normal((m, n))
exact = np.linalg.svd(A)[1]
Omega = rng.standard_normal((n, r + 5))
Q = np.linalg.qr(A @ Omega)[0]
approx = np.linalg.svd(Q.T @ A)[1]
plt.figure(figsize=(8, 4.5))
plt.semilogy(np.arange(1, 16), exact[:15], 'o-', color=BLUE, label='exact')
plt.semilogy(np.arange(1, len(approx) + 1), approx, 'x', color=ORANGE, markersize=10, label='from 10 random vectors')
plt.xlabel('index'); plt.ylabel('singular value'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$Y = A\Omega$ with random $\Omega$ of $k + p$ columns spans, with high probability, nearly the dominant column space. Then $Q = \mathrm{orth}(Y)$ and

$$A \approx Q\,(Q^\mathsf{T}A) \tag{1}$$

an SVD of a matrix with only $k + p$ rows.

## Compute

```python
print(f'exact      {show(exact[:5], 3)}')
print(f'randomised {show(approx[:5], 3)}')
```

```text
exact      [121.506 107.23 98.836 80.331 63.641]
randomised [121.505 107.23 98.836 80.33 63.639]
```

## Check

```python
check((np.abs(exact[:5] - approx[:5]) / exact[:5]).max() < 1e-3, 'the five large values')
print('good directions from random probes')
```

```text
good directions from random probes
```

### Answer

Yes: a few more probes than the rank capture the large singular values almost exactly.

## Limits

It works when the singular values fall quickly; a flat spectrum gives poor approximations.

## Exercises

1. Why $p$ extra columns?
2. Cost compared with a full SVD?

### Solutions

1. To make missing a direction very unlikely.
2. Proportional to $mn(k+p)$ instead of $mn\min(m,n)$.

## Summary

- Randomness is a cheap way to sample a column space.
