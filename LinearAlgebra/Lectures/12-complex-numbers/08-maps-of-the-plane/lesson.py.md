# 12.8 Maps of the complex plane

**Question.** What does $z \mapsto z^2$ do to a square grid, and is it linear?

**You need:** 12.3, 2.1. **You get:** the difference between linear and non-linear maps, seen.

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
def grid_image(f, color):
    for a in np.linspace(0, 1, 6):
        t = np.linspace(0, 1, 60)
        for line in (f(a + 1j * t), f(t + 1j * a)):
            plt.plot(line.real, line.imag, color=color, linewidth=0.8)

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1); grid_image(lambda z: (1 + 1j) * z, BLUE); plt.axis('equal'); plt.title('(1+i) z')
plt.subplot(1, 2, 2); grid_image(lambda z: z * z, ORANGE); plt.axis('equal'); plt.title('z squared')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$z \mapsto az$ is linear: straight lines stay straight and evenly spaced. $z \mapsto z^2$ is not:

$$(z+w)^2 = z^2 + w^2 + 2zw \tag{1}$$

Near a point $z_0$ it still looks like a turn and a stretch, by the number $2z_0$:

$$(z_0 + h)^2 \approx z_0^2 + 2z_0\,h \tag{2}$$

## Compute

```python
z0, h = 0.5 + 0.5j, 1e-4 + 2e-4j
print(f'exact change  {cx((z0 + h) * (z0 + h) - z0 * z0, 8)}')
print(f'linear change {cx(2 * z0 * h, 8)}')
```

```text
exact change  -0.00010003+0.00030004i
linear change -0.0001+0.0003i
```

## Check

```python
z, w = 1 + 0j, 1j
check(abs((z + w) * (z + w) - z * z - w * w) > 1, 'not additive')
check(abs((z0 + h) * (z0 + h) - z0 * z0 - 2 * z0 * h) < 2 * abs(h) * abs(h), 'error of second order')
print('curved far away, a turn-and-stretch nearby')
```

```text
curved far away, a turn-and-stretch nearby
```

### Answer

It bends the lines into parabolas, so it is not linear; yet the curves still cross at right angles.

## Limits

At $z_0 = 0$ the linear part vanishes and angles are doubled.

## Exercises

1. Is $z \mapsto \bar z$ linear over the reals?
2. Is it multiplication by some complex number?

### Solutions

1. Yes.
2. No: it is a mirror, with determinant $-1$.

## Summary

- Linear: straight grid stays a straight grid.
- Smooth maps are linear only up close.
