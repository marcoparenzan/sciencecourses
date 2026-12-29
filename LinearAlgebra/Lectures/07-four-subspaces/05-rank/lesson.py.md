# 7.5 Rank

**Question.** A 3×5 matrix: how many independent columns can it have at most? And independent rows?

**You need:** 7.3. **You get:** the most important number of a matrix.

## The picture

The image of the unit circle shows the rank of a 2×2 matrix:

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
```

```python
t = np.linspace(0, 2 * np.pi, 200)
circle = np.array([np.cos(t), np.sin(t)])
plt.figure(figsize=(12, 4))
for k, M, title in ((1, [[2, 1], [1, 2]], 'rank 2: ellipse'), (2, [[1, 2], [0.5, 1]], 'rank 1: segment'), (3, [[0, 0], [0, 0]], 'rank 0: point')):
    plt.subplot(1, 3, k)
    p = np.array(M) @ circle
    plt.plot(p[0], p[1], color=BLUE, linewidth=2)
    if k == 3:
        plt.plot([0], [0], 'o', color=BLUE)
    plt.grid(True); plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **rank** $r$ is the number of pivots. It equals the dimension of the column space **and** of the row space:

$$r = \dim C(A) = \dim C(A^\mathsf{T}) \le \min(m, n) \tag{1}$$

For products: $\operatorname{rank}(AB) \le \min(\operatorname{rank}A, \operatorname{rank}B)$.

## Compute

```python
M = np.array([[1, 0, 0, 1, 2], [0, 1, 0, 3, 1], [0, 0, 1, 1, 1]])
print(f'rank of M: {np.linalg.matrix_rank(M)}, of its transpose: {np.linalg.matrix_rank(M.T)}')
rng = np.random.default_rng(9)
for k in range(4):
    print(f'random 3x5: rank {np.linalg.matrix_rank(rng.standard_normal((3, 5)))}')
```

```text
rank of M: 3, of its transpose: 3
random 3x5: rank 3
random 3x5: rank 3
random 3x5: rank 3
random 3x5: rank 3
```

## Check

```python
check(np.linalg.matrix_rank(M) == 3 and np.linalg.matrix_rank(M.T) == 3, 'row rank = column rank')
P = np.array([[1, 0], [0, 0]])
Q = np.array([[0, 0], [0, 1]])
print(f'rank P {np.linalg.matrix_rank(P)}, rank Q {np.linalg.matrix_rank(Q)}, rank PQ {np.linalg.matrix_rank(P @ Q)}')
check(np.linalg.matrix_rank(P @ Q) == 0, 'the rank of a product can drop')
```

```text
rank P 1, rank Q 1, rank PQ 0
```

### Answer

Three of each: rows and columns always have the same number.

## Limits

A random matrix has full rank; data that should be of low rank look full because of noise (17.5).

## Exercises

1. What is the rank of $uv^\mathsf{T}$ with $u, v \ne 0$?
2. When is a square matrix invertible?

### Solutions

1. 1.
2. When the rank equals $n$.

## Summary

- Rank: pivots, independent columns, independent rows.
- Multiplying cannot raise it.
