# 11.6 det(AB) = det A · det B

**Question.** $A$ enlarges areas 5 times, $B$ twice. What does $AB$ do, and $A^{-1}$?

**You need:** 3.1, 11.1. **You get:** the multiplication rule.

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
A, B = np.array([[2, 1], [1, 3]]), np.array([[1, 1], [0, 2]])
square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
plt.figure(figsize=(12, 4))
for k, M, title in ((1, np.eye(2), 'area 1'), (2, B, 'after B: area 2'), (3, A @ B, 'then A: area 10')):
    plt.subplot(1, 3, k)
    image = M @ square
    plt.fill(image[0], image[1], color=BLUE, alpha=0.5)
    plt.grid(True); plt.axis('equal'); plt.xlim(-1, 8); plt.ylim(-1, 8); plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

One movement after another multiplies the area factors:

$$\det(AB) = \det A\,\det B \tag{1}$$

Hence $\det A^{-1} = 1/\det A$, $\det A^k = (\det A)^k$. Also $\det A^\mathsf{T} = \det A$.

## Compute

```python
det = np.linalg.det
print(f'det A = {num(det(A), 2)}, det B = {num(det(B), 2)}, det AB = {num(det(A @ B), 2)}')
print(f'det A^-1 = {num(det(np.linalg.inv(A)), 2)}, det A^T = {num(det(A.T), 2)}')
```

```text
det A = 5, det B = 2, det AB = 10
det A^-1 = 0.2, det A^T = 5
```

## Check

```python
rng = np.random.default_rng(12)
for k in range(100):
    M, N = rng.standard_normal((3, 3)), rng.standard_normal((3, 3))
    check(abs(det(M @ N) - det(M) * det(N)) < 1e-8 * (1 + abs(det(M) * det(N))), 'product rule')
check(abs(det(A @ B) - 10) < 1e-12 and abs(det(np.linalg.inv(A)) - 0.2) < 1e-12, '10 and 0.2')
```

### Answer

$AB$ enlarges 10 times; $A^{-1}$ shrinks to $1/5$.

## Limits

There is no such rule for sums.

## Exercises

1. What are the possible determinants of an orthogonal matrix?
2. Of a matrix with $P^2 = P$?

### Solutions

1. $\pm1$.
2. 0 or 1.

## Summary

- Determinants multiply.
- Similar matrices have the same one.
