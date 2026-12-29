# 16.6 Cholesky factorisation

**Question.** What is the "square root" $L$ of $\begin{bmatrix}4&2\\2&3\end{bmatrix}$ with $LL^\mathsf{T}$?

**You need:** 16.5, 5.6. **You get:** the fast factorisation for positive definite matrices.

## The picture

$L$ turns round noise into noise with covariance $A$.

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
A = np.array([[4, 2], [2, 3]])
L = np.linalg.cholesky(A)
rng = np.random.default_rng(4)
cloud = rng.standard_normal((2, 300))
shaped = L @ cloud
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1); plt.plot(cloud[0], cloud[1], 'o', color=GRAY, markersize=3); plt.axis('equal'); plt.xlim(-7, 7); plt.ylim(-7, 7); plt.title('z')
plt.subplot(1, 2, 2); plt.plot(shaped[0], shaped[1], 'o', color=BLUE, markersize=3); plt.axis('equal'); plt.xlim(-7, 7); plt.ylim(-7, 7); plt.title('L z')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A = LL^\mathsf{T}, \qquad L \text{ lower triangular with positive diagonal} \tag{1}$$

It is elimination that uses the symmetry, at half the cost.

## Compute

```python
print('L =\n' + showm(L))
```

```text
L =
[ 2       0 ]
[ 1  1.4142 ]
```

## Check

```python
check(abs(L[0, 0] - 2) < 1e-12 and abs(L[1, 0] - 1) < 1e-12 and abs(L[1, 1] - np.sqrt(2)) < 1e-12, 'entries')
check(np.abs(L @ L.T - A).max() < 1e-12, 'product')
print('factored')
```

```text
factored
```

### Answer

$L = \begin{bmatrix}2&0\\1&\sqrt2\end{bmatrix}$.

## Limits

It fails, usefully, when the matrix is not positive definite.

## Exercises

1. $\det A$ from $L$?
2. Cholesky of $\mathrm{diag}(9, 16)$?

### Solutions

1. The square of the product of the diagonal: 8.
2. $\mathrm{diag}(3,4)$.

## Summary

- Positive definite matrices have triangular square roots.
