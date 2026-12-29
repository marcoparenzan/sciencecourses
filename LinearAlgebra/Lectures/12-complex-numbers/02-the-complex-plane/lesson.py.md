# 12.2 The complex plane

**Question.** What is the distance between $3+4i$ and $-1+i$?

**You need:** 12.1, 1.4. **You get:** complex numbers as points; modulus and argument.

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
```

```python
z, w = 3 + 4j, -1 + 1j
plt.figure(figsize=(6, 6))
arrow((z.real, z.imag), BLUE, label='z = 3+4i'); arrow((w.real, w.imag), ORANGE, label='w = -1+i')
plt.plot([w.real, z.real], [w.imag, z.imag], '--', color=GRAY)
plt.axis('equal'); plt.xlim(-3, 5); plt.ylim(-2, 5); plt.xlabel('real part'); plt.ylabel('imaginary part'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The number $z = a + bi$ is the point $(a, b)$. Its **modulus** is its length, its **argument** the angle from the positive real axis:

$$|z| = \sqrt{a^2 + b^2}, \qquad \arg z = \operatorname{atan2}(b, a) \tag{1}$$

Addition is the addition of arrows, and $|z - w|$ is the distance of the two points.

## Compute

```python
print(f'|z| = {num(abs(z))}, arg z = {num(np.degrees(np.angle(z)), 2)} degrees')
print(f'z + w = {cx(z + w)}')
print(f'|z - w| = {num(abs(z - w))}')
```

```text
|z| = 5, arg z = 53.13 degrees
z + w = 2+5i
|z - w| = 5
```

## Check

```python
check(abs(z) == 5 and abs(abs(z - w) - 5) < 1e-12, 'both lengths are 5')
check(abs(z + w) <= abs(z) + abs(w), 'triangle inequality')
print('distance 5')
```

```text
distance 5
```

### Answer

5, the length of $z - w = 4 + 3i$.

## Limits

The argument is defined only up to whole turns, and $0$ has none.

## Exercises

1. Which numbers have $|z| = 1$?
2. Argument of $-2$?

### Solutions

1. The unit circle.
2. $180^\circ$.

## Summary

- A complex number is a point, or an arrow.
- Modulus is length; argument is angle.
