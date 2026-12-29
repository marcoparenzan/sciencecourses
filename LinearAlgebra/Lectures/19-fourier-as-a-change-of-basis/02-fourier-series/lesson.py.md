# 19.2 Fourier series as coordinates

**Question.** How much of $\sin 3x$ is there in a square wave?

**You need:** 19.1, 10.1. **You get:** coefficients by projection.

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
def simpson(f, a, b, steps=2000):
    """The integral of f from a to b by Simpson's rule."""
    y = f(np.linspace(a, b, steps + 1))
    return (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()) * (b - a) / steps / 3
```

```python
x = np.linspace(0, 2 * np.pi, 600)
plt.figure(figsize=(8, 4.5))
plt.plot(x, np.where(x < np.pi, 1, -1), color=GRAY, linewidth=2, label='square wave')
for terms, color in ((1, BLUE), (3, ORANGE), (10, GREEN)):
    total = sum(4 / (np.pi * (2 * k + 1)) * np.sin((2 * k + 1) * x) for k in range(terms))
    plt.plot(x, total, color=color, label=f'{terms} terms')
plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With orthogonal directions, each coordinate is a projection:

$$b_k = \frac{\langle f, \sin kx\rangle}{\langle \sin kx, \sin kx\rangle} = \frac1\pi\int_0^{2\pi} f(x)\sin kx\,dx \tag{1}$$

For the square wave $b_k = 4/(\pi k)$ for odd $k$, 0 for even.

## Compute

```python
b = np.array([(simpson(lambda v: np.sin(k * v), 0, np.pi) - simpson(lambda v: np.sin(k * v), np.pi, 2 * np.pi)) / np.pi for k in range(1, 8)])
print(f'b1..b7 = {show(b)}')
```

```text
b1..b7 = [1.2732 0.0000 0.4244 0.0000 0.2546 0.0000 0.1819]
```

## Check

```python
check(abs(b[2] - 4 / (3 * np.pi)) < 1e-6 and abs(b[1]) < 1e-6, 'b3 and b2')
print('b3 = 4/(3 pi)')
```

```text
b3 = 4/(3 pi)
```

### Answer

$4/(3\pi) \approx 0.4244$.

## Limits

At a jump the partial sums overshoot by about 9 % of the jump, however many terms (Gibbs).

## Exercises

1. The average of the square wave: which coefficient?
2. Why no cosines here?

### Solutions

1. The constant term, 0.
2. The wave is odd.

## Summary

- A Fourier coefficient is a shadow on one wave.
