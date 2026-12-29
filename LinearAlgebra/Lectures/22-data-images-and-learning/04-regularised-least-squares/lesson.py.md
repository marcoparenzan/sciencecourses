# 22.4 Regularised least squares

**Question.** A polynomial of degree 9 goes through 10 noisy points and oscillates wildly. How can it be tamed?

**You need:** 10.8, 17.7. **You get:** ridge regression.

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
rng = np.random.default_rng(18)
x = np.linspace(0, 1, 10)
y = np.array([np.sin(2 * np.pi * v) + 0.2 * rng.standard_normal() for v in x])

def design(t):
    return np.array([[v ** k for k in range(10)] for v in t])

A = design(x)

def fit(lam):
    return np.linalg.solve(A.T @ A + lam * np.eye(10), A.T @ y)

fine = np.linspace(0, 1, 200)
plt.figure(figsize=(8, 4.5))
plt.plot(x, y, 'o', color=BLACK, label='data')
plt.plot(fine, design(fine) @ np.linalg.solve(A, y), color=ORANGE, label='no penalty')
plt.plot(fine, design(fine) @ fit(1e-4), color=BLUE, linewidth=2, label='λ = 0.0001')
plt.plot(fine, np.sin(2 * np.pi * fine), '--', color=GRAY, label='truth')
plt.ylim(-2.2, 2.2); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\min_x |Ax - b|^2 + \lambda|x|^2 \quad\Longrightarrow\quad (A^\mathsf{T}A + \lambda I)x = A^\mathsf{T}b \tag{1}$$

In SVD terms each direction is damped by $\sigma^2/(\sigma^2+\lambda)$: the weak ones, which carry the noise, almost vanish.

## Compute

```python
free = np.linalg.solve(A, y)
ridge = fit(1e-4)
print(f'size of the coefficients: free {num(np.linalg.norm(free), 1)}, ridge {num(np.linalg.norm(ridge), 2)}')

def off(c):
    return np.sqrt(np.mean((design(fine) @ c - np.sin(2 * np.pi * fine)) ** 2))

print(f'distance from the truth: free {num(off(free), 3)}, ridge {num(off(ridge), 3)}')
```

```text
size of the coefficients: free 793671.5, ridge 24.76
distance from the truth: free 0.671, ridge 0.196
```

## Check

```python
check(np.linalg.norm(ridge) < np.linalg.norm(free) / 10 and off(ridge) < off(free), 'smaller and closer')
print('a little bias, much less variance')
```

```text
a little bias, much less variance
```

### Answer

By penalising large coefficients.

## Limits

$\lambda$ must be chosen, usually on data kept aside.

## Exercises

1. $\lambda \to \infty$?
2. Is (1) always solvable for $\lambda > 0$?

### Solutions

1. $x \to 0$.
2. Yes: positive definite.

## Summary

- Penalties trade exactness for robustness.
