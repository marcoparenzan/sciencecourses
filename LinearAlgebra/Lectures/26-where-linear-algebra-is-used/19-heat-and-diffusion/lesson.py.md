# 26.19 Heat, diffusion and fields

**Question.** A rod is held at 100 degrees at one end and 0 at the other. What is the temperature along it, and how does it get there?

**You need:** 13.10, 15.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Steady temperature, electrostatics | discrete Laplacian | sparse solve (5.9) |
| Cooling and diffusion in time | discrete Laplacian | exponential (15.6) |
| Waves | discrete Laplacian | normal modes (16.9) |
| Fluids and weather | very large sparse matrices | iterative solvers |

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
n = 9
L = np.zeros((n, n))
for i in range(n):
    L[i, i] = -2
    if i > 0:
        L[i, i - 1] = L[i - 1, i] = 1
b = np.zeros(n)
b[0] = 100
steady = np.linalg.solve(-L, b)
x = np.arange(1, n + 1)
plt.figure(figsize=(8, 4.5))
for t in (1, 5, 20):
    plt.plot(x, steady - expm(t * L) @ steady, color=GRAY, label=f't = {t}')
plt.plot(x, steady, 'o-', color=BLUE, linewidth=2, label='steady')
plt.xlabel('position'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $L$ the second differences and $b$ the hot end:

$$u' = Lu + b, \qquad u_\infty = -L^{-1}b, \qquad u(t) = u_\infty - e^{Lt}u_\infty \tag{1}$$

starting from a cold rod.

## Compute

```python
rates = np.linalg.eigvalsh(L)[::-1]
print(f'steady temperatures {show(steady, 1)}')
print(f'slowest rate {num(rates[0])}')
```

```text
steady temperatures [90 80 70 60 50 40 30 20 10]
slowest rate -0.0979
```

## Check

```python
check(np.abs(steady - 10 * (10 - x)).max() < 1e-9, 'a straight line from 90 to 10')
check(np.all(rates < 0), 'everything relaxes')
print('linear profile')
```

```text
linear profile
```

### Answer

A straight line from 100 to 0, approached at a pace set by the smallest eigenvalue.

## Limits

One dimension and a uniform rod; in two or three the matrices grow quickly.
