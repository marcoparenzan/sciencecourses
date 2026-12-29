# 15.6 x' = Ax: the solution is e^(At)x₀

**Question.** Where is the point at $t = 1$ if $x' = y$, $y' = x$ and it starts at $(1,0)$?

**You need:** 15.5, 14.1. **You get:** linear systems of differential equations.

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
```

```python
from scipy.linalg import expm
from scipy.integrate import solve_ivp
A = np.array([[0, 1], [1, 0]])
plt.figure(figsize=(6, 6))
for x in np.arange(-2, 2.5, 0.5):
    for y in np.arange(-2, 2.5, 0.5):
        v = A @ [x, y]
        plt.plot([x, x + 0.12 * v[0]], [y, y + 0.12 * v[1]], color=GRAY, linewidth=1)
t = np.linspace(0, 1, 60)
path = np.array([expm(s * A) @ [1, 0] for s in t])
plt.plot(path[:, 0], path[:, 1], color=BLUE, linewidth=2, label='from (1,0)')
plt.axis('equal'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x' = Ax,\ x(0) = x_0 \quad\Longrightarrow\quad x(t) = e^{At}x_0 \tag{1}$$

With eigenvectors, each coordinate grows alone:

$$x(t) = \sum_k c_k e^{\lambda_k t} v_k, \qquad x_0 = \sum_k c_k v_k \tag{2}$$

Here $\lambda = \pm 1$ and $x(t) = (\cosh t, \sinh t)$.

## Compute

```python
end = path[-1]
print(f'x(1) = {show(end)}')
numeric = solve_ivp(lambda s, y: A @ y, (0, 1), [1, 0], rtol=1e-9, atol=1e-12)
print(f'by stepping: {show(numeric.y[:, -1])}')
```

```text
x(1) = [1.5431 1.1752]
by stepping: [1.5431 1.1752]
```

## Check

```python
check(abs(end[0] - np.cosh(1)) < 1e-12 and abs(end[1] - np.sinh(1)) < 1e-12, 'cosh, sinh')
check(abs(numeric.y[0][-1] - end[0]) < 1e-4, 'the numerical solver agrees')
print('solved')
```

```text
solved
```

### Answer

At $(\cosh 1, \sinh 1) \approx (1.5431, 1.1752)$.

## Limits

Formula (1) needs constant coefficients.

## Exercises

1. Start at $(1,1)$: what path?
2. At $(1,-1)$?

### Solutions

1. $e^t(1,1)$, outward along the line.
2. $e^{-t}(1,-1)$, towards the origin.

## Summary

- Eigen-directions are the straight paths; the rest are combinations.
