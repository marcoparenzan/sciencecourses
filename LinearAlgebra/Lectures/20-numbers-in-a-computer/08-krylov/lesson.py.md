# 20.8 Krylov subspaces

**Question.** How much of a huge matrix can be learnt from $b, Ab, A^2b, \dots$?

**You need:** 13.8, 10.3. **You get:** the idea behind large-scale methods.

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
n = 200
d = np.array([1 + 4.0 * k / 196 if k < 197 else 8 + (k - 196) * 2 for k in range(n)])   # a diagonal matrix with three outliers
A = np.diag(d)
q = [np.ones(n) / np.sqrt(n)]
estimates = []
for k in range(1, 21):
    v = A @ q[-1]
    for again in range(2):
        for u in q:
            v = v - (u @ v) * u
    Qk = np.column_stack(q)
    estimates.append(np.linalg.eigvalsh(Qk.T @ A @ Qk)[::-1])
    q.append(v / np.linalg.norm(v))
plt.figure(figsize=(8, 4.5))
for k in range(20):
    plt.plot(np.full(len(estimates[k]), k + 1.0), estimates[k], 'o', color=BLUE, markersize=3)
plt.xlabel('size of the Krylov space'); plt.ylabel('eigenvalue estimates')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\mathcal{K}_k = \mathrm{span}(b, Ab, \dots, A^{k-1}b) \tag{1}$$

With an orthonormal basis $Q_k$, the small matrix $Q_k^\mathsf{T}AQ_k$ approximates $A$; the outer eigenvalues appear first (Lanczos, Arnoldi).

## Compute

```python
largest = np.array([d[n - 1], d[n - 2], d[n - 3]])
print(f'true largest:      {show(largest, 4)}')
print(f'from 20 vectors:   {show(estimates[-1][:3], 4)}')
```

```text
true largest:      [14 12 10]
from 20 vectors:   [14 12 10]
```

## Check

```python
check(np.abs(estimates[-1][:3] - largest).max() < 1e-6, 'three largest')
print('20 multiplications instead of a 200 x 200 problem')
```

```text
20 multiplications instead of a 200 x 200 problem
```

### Answer

A lot about the extreme eigenvalues and about solutions of systems, with a few dozen multiplications.

## Limits

Eigenvalues inside a dense cluster converge slowly; the basis must be kept orthogonal.

## Exercises

1. Dimension of $\mathcal{K}_k$ if $b$ is an eigenvector?
2. Which method of 20 lives in Krylov spaces?

### Solutions

1. 1.
2. Conjugate gradients.

## Summary

- Repeated multiplication explores the directions that matter.
