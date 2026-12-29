# 19.1 Sines and cosines as orthogonal directions

**Question.** Are $\sin x$ and $\sin 2x$ at right angles?

**You need:** 9.8, 6.1. **You get:** functions as perpendicular arrows.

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
def simpson(f, a, b, steps=2000):
    """The integral of f from a to b by Simpson's rule."""
    y = f(np.linspace(a, b, steps + 1))
    return (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()) * (b - a) / steps / 3
```

```python
x = np.linspace(0, 2 * np.pi, 400)
plt.figure(figsize=(8, 4.5))
plt.plot(x, np.sin(x), color=BLUE, label='sin x'); plt.plot(x, np.sin(2 * x), color=ORANGE, label='sin 2x')
product = np.sin(x) * np.sin(2 * x)
plt.fill_between(x, 0 * x, product, color=GRAY, alpha=0.4)
plt.legend(loc='upper right'); plt.title('the areas of the product cancel')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $\langle f, g\rangle = \int_0^{2\pi} fg\,dx$, the functions $1, \cos kx, \sin kx$ are mutually orthogonal:

$$\langle \sin mx, \sin nx\rangle = \pi\,\delta_{mn} \quad (m, n \ge 1) \tag{1}$$

## Compute

```python
def product_of(m, n):
    return simpson(lambda v: np.sin(m * v) * np.sin(n * v), 0, 2 * np.pi)

print(f'<sin x, sin 2x> = {num(product_of(1, 2), 8)}')
print(f'<sin x, sin x> = {num(product_of(1, 1), 8)}')
```

```text
<sin x, sin 2x> = 0
<sin x, sin x> = 3.14159265
```

## Check

```python
for m in range(1, 5):
    for n in range(1, 5):
        check(abs(product_of(m, n) - (np.pi if m == n else 0)) < 1e-6, 'orthogonality')
print('a set of perpendicular directions')
```

```text
a set of perpendicular directions
```

### Answer

Yes: the integral of their product is zero.

## Limits

Orthogonality depends on the interval: on $[0, 1]$ these two are not orthogonal.

## Exercises

1. Length of $\sin x$?
2. $\langle 1, \cos x\rangle$?

### Solutions

1. $\sqrt\pi$.
2. 0.

## Summary

- Waves of different frequency are perpendicular.
