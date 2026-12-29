# 17.3 A = UΣVᵀ: rotate, stretch, rotate

**Question.** Can any $2\times2$ matrix be done as two turns (or mirrors) and one stretch?

**You need:** 17.2, 3.1. **You get:** the decomposition as three movements.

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
A = np.array([[1, 1], [0, 1]])
U, S, Vt = svd_signed(A)
D = np.diag(S)
steps = [('start', np.eye(2)), ('V^T', Vt), ('Σ V^T', D @ Vt), ('U Σ V^T', U @ D @ Vt)]
t = np.linspace(0, 2 * np.pi, 200)
plt.figure(figsize=(12, 3.5))
for k in range(4):
    plt.subplot(1, 4, k + 1)
    name, M = steps[k]
    image = M @ np.array([np.cos(t), np.sin(t)])
    plt.plot(image[0], image[1], color=GRAY)
    arrow(M[:, 0], BLUE); arrow(M[:, 1], ORANGE)
    plt.axis('equal'); plt.xlim(-1.8, 1.8); plt.ylim(-1.8, 1.8); plt.title(name)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For any $m \times n$ matrix

$$A = U\Sigma V^\mathsf{T} = \sum_k \sigma_k u_k v_k^\mathsf{T} \tag{1}$$

with $U$, $V$ orthogonal and $\Sigma$ diagonal, not negative.

## Compute

```python
print(f'stretches {show(S)}')
print(f'det U = {np.linalg.det(U):.0f}, det V = {np.linalg.det(Vt):.0f}')
print('U S V^T =\n' + showm(steps[3][1]))
```

```text
stretches [1.6180 0.6180]
det U = 1, det V = 1
U S V^T =
[ 1  1 ]
[ 0  1 ]
```

## Check

```python
check(np.abs(steps[3][1] - A).max() < 1e-9, 'rebuilt')
phi = (1 + np.sqrt(5)) / 2
check(abs(S[0] - phi) < 1e-9 and abs(S[1] - 1 / phi) < 1e-9, 'golden ratio')
print('even a shear is turn, stretch, turn')
```

```text
even a shear is turn, stretch, turn
```

### Answer

Yes, always. For the shear the stretches are the golden ratio and its inverse.

## Limits

$U$ or $V$ may be a mirror rather than a turn.

## Exercises

1. The SVD of a positive definite matrix?
2. $A^{-1}$ from (1)?

### Solutions

1. The spectral decomposition: $U = V = Q$.
2. $V\Sigma^{-1}U^\mathsf{T}$.

## Summary

- Every linear map is rotate, stretch along axes, rotate.
