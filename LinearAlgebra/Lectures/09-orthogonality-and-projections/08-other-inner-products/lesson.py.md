# 9.8 Inner products other than the dot product

**Question.** Can $(2,1)$ and $(2,-1)$ be "at right angles"?

**You need:** 1.5, 6.1. **You get:** that angle and length are a choice.

## The picture

With the product $\langle u, v\rangle = u_1v_1 + 4u_2v_2$ the unit "circle" is an ellipse:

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
t = np.linspace(0, 2 * np.pi, 200)
plt.figure()
plt.plot(np.cos(t), np.sin(t) / 2, color=BLUE, linewidth=2, label='length 1')
arrow((2, 1), ORANGE, label='(2, 1)'); arrow((2, -1), '#1b9e5a', label='(2, -1)')
plt.grid(True); plt.axis('equal'); plt.xlim(-1.5, 3); plt.ylim(-1.5, 1.5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

An **inner product** is linear in each entry, symmetric, and positive: $\langle v, v\rangle > 0$ for $v \ne 0$. In $\mathbb{R}^n$ each one is

$$\langle u, v\rangle = u^\mathsf{T} M v \tag{1}$$

with $M$ symmetric positive definite (16.5). For functions, an integral:

$$\langle f, g\rangle = \int_a^b f(x)\,g(x)\,dx \tag{2}$$

## Compute

```python
M = np.array([[1, 0], [0, 4]])

def product(u, v):
    return np.dot(u, M @ v)

def integral(f, a, b, steps=2000):
    y = f(np.linspace(a, b, steps + 1))
    return (y.sum() - (y[0] + y[-1]) / 2) * (b - a) / steps

print(f'<(2,1),(2,-1)> = {product([2, 1], [2, -1])}, dot = {np.dot([2, 1], [2, -1])}')
sc = integral(lambda x: np.sin(x) * np.cos(x), 0, 2 * np.pi)
mantissa, exponent = f'{sc:.2E}'.split('E')
print(f"<sin, cos> = {mantissa.rstrip('0').rstrip('.')}E{int(exponent):+d}, <sin, sin> = {num(integral(lambda x: np.sin(x) ** 2, 0, 2 * np.pi))}")
```

```text
<(2,1),(2,-1)> = 0, dot = 3
<sin, cos> = -8.89E-17, <sin, sin> = 3.1416
```

## Check

```python
check(product([2, 1], [2, -1]) == 0 and abs(sc) < 1e-10, 'orthogonal')
print('orthogonal in their own products')
```

```text
orthogonal in their own products
```

### Answer

Yes, in the product $u_1v_1 + 4u_2v_2$, though not in the ordinary one.

## Limits

In relativity one uses a product that is not positive; it is not an inner product in this sense.

## Exercises

1. What is the length of $(0,1)$ in the product above?
2. Is $u_1v_1 - u_2v_2$ an inner product?

### Solutions

1. 2.
2. No: $(0,1)$ would have negative square length.

## Summary

- Choose an inner product and you have lengths, angles and projections.
- Functions have them too: the door to Fourier (19.1).
