# 26.13 Data and machine learning

**Question.** In which direction does a cloud of points vary most?

**You need:** 10.6, 17.3, 16.2.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Fit a line or a model | design matrix | least squares (10.6) |
| Reduce the number of variables | data matrix | SVD, principal components (17.5) |
| Recommend films or products | users × items | low rank (17.5) |
| Neural networks | weight matrices | composition with a bend (3.1) |
| Training | Hessian matrix | gradient descent, eigenvalues (16.7) |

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
rng = np.random.default_rng(9)
cloud = []
for i in range(200):
    a, b = 2 * rng.standard_normal(), 0.5 * rng.standard_normal()
    cloud.append([a * 0.8 - b * 0.6, a * 0.6 + b * 0.8])
cloud = np.array(cloud)
X = cloud - cloud.mean(axis=0)
U, S, Vt = svd_signed(X)
first = Vt[0]
plt.figure(figsize=(6, 6))
plt.plot(cloud[:, 0], cloud[:, 1], 'o', color=GRAY, markersize=3)
arrow(first * S[0] / np.sqrt(199) * 2, BLUE, label='first component')
arrow(Vt[1] * S[1] / np.sqrt(199) * 2, ORANGE, label='second')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Centre the data (subtract the mean), one point per row of $X$, and factor $X = U\Sigma V^\mathsf{T}$. The rows of $V^\mathsf{T}$ are the **principal directions**; $\sigma_k^2/(n-1)$ is the variance along them.

## Compute

```python
print(f'direction {show(first, 3)}, share of variance {num(S[0] * S[0] / (S[0] * S[0] + S[1] * S[1]), 3)}')
```

```text
direction [-0.811 -0.585], share of variance 0.935
```

## Check

```python
check(abs(abs(first @ np.array([0.8, 0.6])) - 1) < 0.01, 'close to the direction used to build the data')
print('main direction recovered')
```

```text
main direction recovered
```

### Answer

Along the first right singular vector: here close to $(0.8, 0.6)$ (the sign of a direction is arbitrary), with more than 90 % of the variance.

## Limits

Principal components find straight directions only, and depend on the units of the variables.
