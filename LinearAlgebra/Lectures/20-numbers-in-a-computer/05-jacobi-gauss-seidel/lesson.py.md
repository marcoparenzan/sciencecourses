# 20.5 Iterative solvers: Jacobi and Gauss-Seidel

**Question.** How can a system be solved by repeatedly correcting a guess?

**You need:** 14.4, 4.1. **You get:** the simplest iterations and when they converge.

## The picture

Gauss-Seidel moves to one line, then to the other.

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
A = np.array([[2, 1], [1, 2]])
b = np.array([3, 3])
x = np.array([3.0, 2.0])
path = [x.copy()]
for k in range(5):
    x[0] = (b[0] - x[1]) / 2; path.append(x.copy())
    x[1] = (b[1] - x[0]) / 2; path.append(x.copy())
path = np.array(path)
plt.figure(figsize=(6, 6))
s = np.linspace(0, 3, 2)
plt.plot(s, 3 - 2 * s, color=GRAY); plt.plot(s, (3 - s) / 2, color=GRAY)
plt.plot(path[:, 0], path[:, 1], 'o-', color=BLUE, label='Gauss-Seidel')
plt.axis('equal'); plt.xlim(0, 3.2); plt.ylim(0, 2.6); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Split $A = M - N$ with $M$ easy, and iterate $Mx_{k+1} = Nx_k + b$. The error obeys $e_{k+1} = M^{-1}Ne_k$, so it converges exactly when

$$\rho(M^{-1}N) < 1 \tag{1}$$

Jacobi: $M$ = diagonal. Gauss-Seidel: $M$ = lower triangle.

## Compute

```python
jacobi = np.linalg.inv(np.array([[2, 0], [0, 2]])) @ np.array([[0, -1], [-1, 0]])
seidel = np.linalg.inv(np.array([[2, 0], [1, 2]])) @ np.array([[0, -1], [0, 0]])

def rho(M):
    return np.abs(np.linalg.eigvals(M)).max()

print(f'spectral radius: Jacobi {num(rho(jacobi), 3)}, Gauss-Seidel {num(rho(seidel), 3)}')
print(f'after 5 sweeps: {show(x, 6)}')
```

```text
spectral radius: Jacobi 0.5, Gauss-Seidel 0.25
after 5 sweeps: [0.998047 1.000977]
```

## Check

```python
check(abs(rho(jacobi) - 0.5) < 1e-6 and abs(rho(seidel) - 0.25) < 1e-6, '1/2 and 1/4')
check(abs(x[0] - 1) < 0.01 and abs(x[1] - 1) < 0.01, 'converging to (1,1)')
print('Gauss-Seidel twice as fast here')
```

```text
Gauss-Seidel twice as fast here
```

### Answer

Solve each equation for its own unknown using the latest values of the others, and repeat.

## Limits

It may diverge. Diagonal dominance, or (for Gauss-Seidel) positive definiteness, guarantees convergence.

## Exercises

1. Swap the two equations: what happens?
2. Cost of one sweep for a sparse matrix?

### Solutions

1. The radius becomes 2: divergence.
2. Proportional to the non-zeros.

## Summary

- Convergence is a spectral radius below 1.
