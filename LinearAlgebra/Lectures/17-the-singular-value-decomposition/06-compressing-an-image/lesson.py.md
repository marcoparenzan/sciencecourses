# 17.6 Compressing an image

**Question.** How many numbers are needed to keep a $64\times64$ picture at rank 8?

**You need:** 17.5. **You get:** low rank, visible.

## The picture

A drawn picture: a disc, a bar and a gradient.

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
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
n = 64
P = np.zeros((n, n))
for i in range(n):
    for j in range(n):
        P[i, j] = 0.3 * j / n
        if (i - 22) ** 2 + (j - 22) ** 2 < 196:
            P[i, j] = 1
        if 42 < i < 52 and 8 < j < 56:
            P[i, j] = 0.7
U, S, Vt = svd_signed(P)

def keep(k):
    return U[:, :k] @ np.diag(S[:k]) @ Vt[:k]

plt.figure(figsize=(12, 3.5))
for index, k in enumerate([1, 4, 8, 64]):
    plt.subplot(1, 4, index + 1)
    plt.imshow(keep(k), extent=(0, n, 0, n), interpolation='nearest', aspect='auto', vmin=0, vmax=1)
    plt.axis('equal'); plt.title('full' if k == n else f'rank {k}')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Rank $k$ needs $k$ columns $u$, $k$ rows $v$ and $k$ numbers $\sigma$:

$$k(m + n + 1) \text{ numbers instead of } mn \tag{1}$$

## Compute

```python
total = np.sum(S * S)
for k in (1, 4, 8, 16):
    print(f'rank {k:2d}: {k * (2 * n + 1):5d} numbers, energy kept {np.sum(S[:k] ** 2) / total:.4f}')
```

```text
rank  1:   129 numbers, energy kept 0.8758
rank  4:   516 numbers, energy kept 0.9811
rank  8:  1032 numbers, energy kept 0.9979
rank 16:  2064 numbers, energy kept 1.0000
```

## Check

```python
R8 = keep(8)
err = np.sqrt(np.sum((P - R8) ** 2))
check(abs(err - np.sqrt(np.sum(S[8:] ** 2))) < 1e-9, 'error from the dropped values')
check(8 * (2 * n + 1) == 1032, 'count')
print(f'{n * n} -> 1032 numbers')
```

```text
4096 -> 1032 numbers
```

### Answer

1032 instead of 4096.

## Limits

Real image formats use cosine transforms (19.8), which need no basis stored for each picture.

## Exercises

1. Rank of a picture made of vertical stripes?
2. At which $k$ does (1) stop saving, for this size?

### Solutions

1. 1.
2. Above $k = 4096/129 \approx 31$.

## Summary

- A few singular values often carry most of a picture.
