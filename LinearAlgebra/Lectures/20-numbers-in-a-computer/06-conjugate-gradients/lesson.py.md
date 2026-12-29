# 20.6 Conjugate gradients

**Question.** Can a symmetric positive definite system of size $n$ be solved in $n$ steps of multiplication?

**You need:** 16.5, 9.4. **You get:** the standard iterative method.

## The picture

Steepest descent zig-zags; conjugate gradients arrive in two steps in the plane.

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
A = np.array([[8, 2], [2, 1]])
b = np.array([0, 0])
start = np.array([-1.0, 4.0])
steepest = [start]
x = start
for k in range(8):
    r = b - A @ x
    a = (r @ r) / (r @ A @ r)
    x = x + a * r
    steepest.append(x)

def conjugate_gradients(M, rhs, begin, steps):
    path = [begin]
    y = begin
    r = rhs - M @ y
    d = r
    for k in range(steps):
        if np.linalg.norm(r) <= 1e-12:
            break
        Md = M @ d
        a = (r @ r) / (d @ Md)
        y = y + a * d
        path.append(y)
        following = r - a * Md
        beta = (following @ following) / (r @ r)
        d = following + beta * d
        r = following
    return np.array(path)

cg = conjugate_gradients(A, b, start, 2)
steepest = np.array(steepest)
plt.figure(figsize=(6, 6))
g = np.linspace(-3, 3, 60)
h = np.linspace(-2, 5, 60)
u, v = np.meshgrid(g, h)
plt.contour(g, h, 4 * u * u + 2 * u * v + 0.5 * v * v, [0.5, 2, 4, 8, 16, 32], colors=GRAY)
plt.plot(steepest[:, 0], steepest[:, 1], 'o-', color=ORANGE, label='steepest descent')
plt.plot(cg[:, 0], cg[:, 1], 'o-', color=BLUE, linewidth=2, label='conjugate gradients')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Solving $Ax = b$ is minimising $\tfrac12x^\mathsf{T}Ax - b^\mathsf{T}x$. The directions are chosen **$A$-orthogonal**, $d_i^\mathsf{T}Ad_j = 0$, so each step never spoils the previous ones: at most $n$ steps.

## Compute

```python
rng = np.random.default_rng(13)
n = 30
B = rng.standard_normal((n, n))
S = B.T @ B + 30 * np.eye(n)
rhs = rng.standard_normal(n)
path = conjugate_gradients(S, rhs, np.zeros(n), n)

def short(v):
    mantissa, exponent = f'{v:.1E}'.split('E')
    return f'{mantissa}E{int(exponent)}'

print(f'n = {n}: {len(path) - 1} steps, residual {short(np.linalg.norm(rhs - S @ path[-1]))}')
```

```text
n = 30: 23 steps, residual 8.1E-13
```

## Check

```python
check(np.linalg.norm(cg[-1]) < 1e-9, 'two steps in two dimensions')
check(np.linalg.norm(rhs - S @ path[-1]) < 1e-6, 'solved')
print('only multiplications by A are needed')
```

```text
only multiplications by A are needed
```

### Answer

Yes, in exact arithmetic; in practice far fewer give a good answer.

## Limits

Positive definiteness is required, and rounding spoils the exact $n$-step property. Slow convergence is cured by preconditioning.

## Exercises

1. Steps when $A = cI$?
2. What does the method need of $A$?

### Solutions

1. One.
2. Only the ability to multiply by it.

## Summary

- Search directions orthogonal in the energy of $A$.
