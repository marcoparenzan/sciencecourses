# 17.2 Singular values and singular vectors

**Question.** Which perpendicular pair stays perpendicular under $A$?

**You need:** 17.1. **You get:** $Av_k = \sigma_k u_k$.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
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
A = np.array([[3, 0], [4, 5]])
U, S, Vt = svd_signed(A)
V = Vt.T
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1); circle(); arrow(V[:, 0], BLUE, label='v1'); arrow(V[:, 1], ORANGE, label='v2'); plt.axis('equal'); plt.xlim(-1.5, 1.5); plt.ylim(-1.5, 1.5); plt.legend(loc='lower left'); plt.title('in')
plt.subplot(1, 2, 2); arrow(A @ V[:, 0], BLUE, label='A v1'); arrow(A @ V[:, 1], ORANGE, label='A v2'); plt.axis('equal'); plt.xlim(-7, 7); plt.ylim(-1, 7); plt.legend(loc='lower left'); plt.title('out')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

There are orthonormal $v_1, \dots$ (inputs) and $u_1, \dots$ (outputs) with

$$A v_k = \sigma_k u_k \tag{1}$$

The $v_k$ are eigenvectors of $A^\mathsf{T}A$, the $u_k = Av_k/\sigma_k$ of $AA^\mathsf{T}$.

## Compute

```python
print('V =\n' + showm(V))
print('U =\n' + showm(U))
```

```text
V =
[ 0.7071   0.7071 ]
[ 0.7071  -0.7071 ]
U =
[ 0.3162   0.9487 ]
[ 0.9487  -0.3162 ]
```

## Check

```python
for k in range(2):
    check(np.linalg.norm(A @ V[:, k] - S[k] * U[:, k]) < 1e-9, 'A v = s u')
check(abs(U[:, 0] @ U[:, 1]) < 1e-9 and abs(V[:, 0] @ V[:, 1]) < 1e-9, 'both pairs perpendicular')
check(abs(abs(V[0, 0]) - np.sqrt(0.5)) < 1e-9, '(1,1)')
print('singular vectors')
```

```text
singular vectors
```

### Answer

$v_1 = (1,1)/\sqrt2$ and $v_2 = (1,-1)/\sqrt2$, up to sign.

## Limits

When $\sigma_1 = \sigma_2$ any perpendicular pair serves.

## Exercises

1. $A^\mathsf{T}u_k$?
2. Signs of $u_k$ and $v_k$?

### Solutions

1. $\sigma_k v_k$.
2. They can be flipped together.

## Summary

- Two orthonormal bases in which the matrix only stretches.
