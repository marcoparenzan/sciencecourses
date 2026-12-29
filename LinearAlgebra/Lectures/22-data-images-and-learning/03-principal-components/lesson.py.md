# 22.3 Principal components

**Question.** Four measurements per item: how many numbers really vary?

**You need:** 22.2, 17.5. **You get:** dimension reduction.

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
def svd_signed(A):
    """Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive."""
    U, S, Vt = np.linalg.svd(np.array(A, dtype=float), full_matrices=False)
    for j in range(len(S)):
        size = np.abs(U[:, j])
        if U[int(np.argmax(size >= size.max() - 1e-9)), j] < 0:
            U[:, j], Vt[j] = -U[:, j], -Vt[j]
    return U, S, Vt
```

```python
rng = np.random.default_rng(17)
data = []
for i in range(150):
    a, b = rng.standard_normal(), rng.standard_normal()
    data.append([2 * a + 0.1 * rng.standard_normal(), a + b + 0.1 * rng.standard_normal(),
                 -a + 2 * b + 0.1 * rng.standard_normal(), b + 0.1 * rng.standard_normal()])
data = np.array(data)
X = data - data.mean(axis=0)
U, S, Vt = svd_signed(X)
share = S * S / np.sum(S * S)
plt.figure(figsize=(10, 4.5))
plt.subplot(1, 2, 1); plt.bar([1, 2, 3, 4], share, color=BLUE); plt.title('share of variance')
plt.subplot(1, 2, 2); plt.plot(S[0] * U[:, 0], S[1] * U[:, 1], 'o', color=GRAY, markersize=3); plt.axis('equal'); plt.title('first two components')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$X = U\Sigma V^\mathsf{T}$: the columns of $U\Sigma$ are the coordinates of the items in the principal directions, and keeping $k$ of them loses a share

$$\frac{\sigma_{k+1}^2 + \cdots}{\sigma_1^2 + \cdots} \tag{1}$$

## Compute

```python
print(f'shares {show(share, 4)}')
print(f'two components keep {num(share[0] + share[1])}')
```

```text
shares [0.6286 0.3695 0.0011 0.0009]
two components keep 0.998
```

## Check

```python
check(share[0] + share[1] > 0.98 and share[2] < 0.01, 'two directions carry it')
print('four measurements, two quantities')
```

```text
four measurements, two quantities
```

### Answer

Two: the data were built from two hidden numbers plus small noise.

## Limits

Deciding "how many" needs a judgement about noise; components need not have a meaning.

## Exercises

1. What if one variable is multiplied by 1000?
2. Are the component scores correlated?

### Solutions

1. It dominates the first component.
2. No.

## Summary

- Few directions often explain most of the variation.
