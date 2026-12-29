# 10.9 Orthogonal polynomials

**Question.** Which parabola is closest to $e^x$ on the whole interval $[-1,1]$?

**You need:** 9.8, 10.3. **You get:** Gram-Schmidt on functions.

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
def sci(x):
    """A number as 1.23E-4, with at most two decimals."""
    mantissa, exponent = f'{x:.2E}'.split('E')
    return f"{mantissa.rstrip('0').rstrip('.')}E{int(exponent):+d}"
def simpson(f, a, b, steps=2000):
    """The integral of f from a to b by Simpson's rule."""
    y = f(np.linspace(a, b, steps + 1))
    return (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()) * (b - a) / steps / 3
```

```python
P = [lambda x: 0 * x + 1, lambda x: x, lambda x: x * x - 1.0 / 3]

def product(f, g):
    return simpson(lambda x: f(x) * g(x), -1, 1)

c = [product(np.exp, p) / product(p, p) for p in P]

def best(x):
    return c[0] * P[0](x) + c[1] * P[1](x) + c[2] * P[2](x)

t = np.linspace(-1, 1, 200)
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
for p, color in zip(P, (BLUE, ORANGE, '#1b9e5a')):
    plt.plot(t, p(t), color=color, linewidth=2)
plt.grid(True); plt.title('orthogonal on [-1, 1]')
plt.subplot(1, 2, 2); plt.plot(t, np.exp(t), color=BLACK, linewidth=2, label='exp'); plt.plot(t, best(t), '--', color=BLUE, linewidth=2, label='best parabola'); plt.grid(True); plt.legend(loc='upper left'); plt.title('closest')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $\langle f,g\rangle = \int_{-1}^1 fg$, Gram-Schmidt on $1, x, x^2$ gives the **Legendre** polynomials $1,\ x,\ x^2 - \tfrac13$. Being orthogonal, each coefficient is found alone:

$$c_k = \frac{\langle f, p_k\rangle}{\langle p_k, p_k\rangle} \tag{1}$$

## Compute

```python
print(f'c = {show(c, 4)}')
print(f'<1, x^2 - 1/3> = {sci(product(P[0], P[2]))}')
```

```text
c = [1.1752 1.1036 0.5367]
<1, x^2 - 1/3> = -8.29E-18
```

## Check

The error is orthogonal to all three, and Taylor's parabola is worse:

```python
def error(x):
    return np.exp(x) - best(x)

for p in P:
    check(abs(product(error, p)) < 1e-9, 'orthogonal error')
mine = np.sqrt(product(error, error))

def taylor(x):
    return np.exp(x) - (1 + x + x * x / 2)

other = np.sqrt(product(taylor, taylor))
print(f'error: best {num(mine)}, Taylor {num(other)}')
check(mine < other, 'best is better')
```

```text
error: best 0.038, Taylor 0.0948
```

### Answer

$c_0 + c_1 x + c_2(x^2 - \tfrac13)$ with $c \approx (1.1752, 1.1036, 0.5367)$.

## Limits

"Closest" depends on the inner product: with another weight we get other polynomials (Chebyshev among them).

## Exercises

1. What is the next Legendre polynomial?
2. Why do the lower coefficients not change when the degree grows?

### Solutions

1. $x^3 - \tfrac35 x$.
2. Because of orthogonality.

## Summary

- Functions have projections.
- With an orthogonal basis each coefficient is independent.
