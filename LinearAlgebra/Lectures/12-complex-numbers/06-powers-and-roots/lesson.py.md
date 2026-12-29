# 12.6 Powers and roots

**Question.** Which numbers have $z^5 = 1$?

**You need:** 12.3. **You get:** de Moivre's rule and the roots of unity.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
def cx(z, digits=4):
    """A complex number as a+bi, or a list of them, with at most this many decimals."""
    if np.ndim(z) > 0:
        return '[' + '  '.join(cx(v, digits) for v in np.asarray(z).flatten()) + ']'
    z = complex(z)
    re, im = num(z.real, digits), num(z.imag, digits)
    if im == '0':
        return re
    unit = 'i' if im == '1' else '-i' if im == '-1' else im + 'i'
    return unit if re == '0' else re + ('' if unit.startswith('-') else '+') + unit
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
roots = np.exp(2j * np.pi * np.arange(5) / 5)
plt.figure(figsize=(6, 6))
circle()
for r in roots:
    arrow((r.real, r.imag), BLUE)
closed = np.append(roots, roots[0])
plt.plot(closed.real, closed.imag, '--', color=ORANGE, label='regular pentagon')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

From "lengths multiply, angles add":

$$\big(r(\cos\theta + i\sin\theta)\big)^n = r^n(\cos n\theta + i\sin n\theta) \tag{1}$$

So $z^n = 1$ needs $r = 1$ and $n\theta$ a whole number of turns:

$$z_k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}, \qquad k = 0, \dots, n-1 \tag{2}$$

## Compute

```python
print(cx(roots, 3))
print(f'sum of the roots = {cx(roots.sum(), 3)}')
```

```text
[1  0.309+0.951i  -0.809+0.588i  -0.809-0.588i  0.309-0.951i]
sum of the roots = 0
```

## Check

```python
for r in roots:
    check(abs(r**5 - 1) < 1e-12, 'fifth power is 1')
check(abs(roots.sum()) < 1e-12, 'they sum to zero')
print('five roots')
```

```text
five roots
```

### Answer

The five corners of a regular pentagon on the unit circle, one of them at 1.

## Limits

$z^n = a$ has $n$ solutions for $a \ne 0$: there is no single "the" $n$-th root.

## Exercises

1. The roots of $z^4 = 1$?
2. One square root of $i$?

### Solutions

1. $1, i, -1, -i$.
2. $(1+i)/\sqrt2$.

## Summary

- Powers multiply the angle.
- The roots of unity are evenly spaced on the circle.
