# 13.8 The power method

**Question.** How can we find the largest eigenvalue using only multiplications?

**You need:** 13.1. **You get:** the simplest eigenvalue algorithm.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
A = np.array([[2, 1], [1, 2]])
x = np.array([1.0, 0])
plt.figure(figsize=(6, 6))
circle()
estimates = []
for k in range(8):
    arrow(x, BLUE)
    y = A @ x
    estimates.append(x @ y)
    x = y / np.linalg.norm(y)
arrow(x, BLACK, label='after 8 steps')
plt.axis('equal'); plt.xlim(-0.2, 1.4); plt.ylim(-0.2, 1.4); plt.legend(loc='lower right'); plt.title('the arrow leans to (1,1)')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Write $x = \sum c_k v_k$ in eigenvectors. Then

$$A^m x = \sum_k c_k \lambda_k^m v_k = \lambda_1^m\Big(c_1 v_1 + \sum_{k>1} c_k (\lambda_k/\lambda_1)^m v_k\Big) \tag{1}$$

If $|\lambda_1| > |\lambda_k|$ and $c_1 \ne 0$, the direction tends to $v_1$. The error shrinks by $|\lambda_2/\lambda_1|$ per step.

## Compute

```python
print(f'estimates {show(estimates, 6)}')
```

```text
estimates [2 2.8 2.97561 2.99726 2.999695 2.999966 2.999996 3]
```

## Check

```python
check(abs(estimates[-1] - 3) < 1e-6, 'tends to 3')
check(abs(x[0] - x[1]) < 1e-3, 'tends to (1,1)')
print('largest eigenvalue 3')
```

```text
largest eigenvalue 3
```

### Answer

Apply the matrix again and again, rescaling each time: the arrow turns towards the dominant eigenvector, and $x^\mathsf{T}Ax$ tends to $\lambda_1$.

## Limits

It fails when two eigenvalues share the largest modulus, for instance a complex pair.

## Exercises

1. How to get the smallest eigenvalue?
2. Starting exactly at $(1,-1)$, what happens?

### Solutions

1. Iterate with $A^{-1}$, solving a system each step.
2. It stays there: $c_1 = 0$.

## Summary

- Repeated application picks out the dominant direction.
