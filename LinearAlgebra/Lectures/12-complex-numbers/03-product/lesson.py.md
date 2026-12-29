# 12.3 Product: lengths multiply, angles add

**Question.** What does multiplication by $1+i$ do to the plane?

**You need:** 12.2. **You get:** the geometry of the product.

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
```

```python
a = 1 + 1j
xs, ys = np.array([0, 2, 2, 0, 0]), np.array([0, 0, 1, 1, 0])
corners = a * (xs + 1j * ys)
plt.figure(figsize=(6, 6))
plt.fill(xs, ys, color=BLUE, alpha=0.3, label='a rectangle')
plt.fill(corners.real, corners.imag, color=ORANGE, alpha=0.3, label='times 1+i')
plt.axis('equal'); plt.xlim(-2, 3); plt.ylim(-1, 4); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$(a+bi)(c+di) = (ac - bd) + (ad + bc)i \tag{1}$$

from which

$$|zw| = |z|\,|w|, \qquad \arg(zw) = \arg z + \arg w \tag{2}$$

Multiplying by $w$ **turns by $\arg w$ and stretches by $|w|$**.

## Compute

```python
print(f'|1+i| = {num(abs(a))}, angle = {num(np.degrees(np.angle(a)), 2)}')
print(f'(2+i)(1+i) = {cx((2 + 1j) * a)}')
```

```text
|1+i| = 1.4142, angle = 45
(2+i)(1+i) = 1+3i
```

## Check

Fifty random pairs obey (2):

```python
rng = np.random.default_rng(1)
for k in range(50):
    z = complex(rng.standard_normal(), rng.standard_normal())
    w = complex(rng.standard_normal(), rng.standard_normal())
    check(abs(abs(z * w) - abs(z) * abs(w)) < 1e-12, 'lengths multiply')
    turned = abs(z * w) * np.exp(1j * (np.angle(z) + np.angle(w)))
    check(abs(z * w / turned - 1) < 1e-12, 'angles add')
check(abs(abs(a) - np.sqrt(2)) < 1e-12 and abs(np.degrees(np.angle(a)) - 45) < 1e-12, 'sqrt 2, 45 degrees')
print('lengths multiply, angles add')
```

```text
lengths multiply, angles add
```

### Answer

A turn by $45^\circ$ and a stretch by $\sqrt2$.

## Limits

This product exists in the plane. There is no such product of arrows in space.

## Exercises

1. $(1+i)^2$?
2. Which $w$ turns by $90^\circ$ and doubles?

### Solutions

1. $2i$.
2. $2i$.

## Summary

- Lengths multiply, angles add.
- Multiplication by a number is a turn and a stretch.
