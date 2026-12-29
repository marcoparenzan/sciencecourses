# 12.4 Conjugate and division

**Question.** What is $(3+4i)/(1+2i)$?

**You need:** 12.3. **You get:** the mirror $\bar z$ and how to divide.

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
z, w = 3 + 4j, 1 + 2j
plt.figure(figsize=(6, 6))
for value, color, label in ((w, BLUE, 'w'), (w.conjugate(), ORANGE, 'conjugate of w'), (z / w, '#1b9e5a', 'z / w')):
    arrow((value.real, value.imag), color, label=label)
plt.axis('equal'); plt.xlim(-1, 4); plt.ylim(-3, 3); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **conjugate** $\bar w = c - di$ is the mirror image in the real axis, and

$$w\bar w = |w|^2 \tag{1}$$

is real. So to divide, multiply top and bottom by $\bar w$:

$$\frac{z}{w} = \frac{z\bar w}{|w|^2}, \qquad w \ne 0 \tag{2}$$

## Compute

```python
print(f'w * conj(w) = {cx(w * w.conjugate())}')
print(f'z * conj(w) = {cx(z * w.conjugate())}')
print(f'z / w = {cx(z / w)}')
```

```text
w * conj(w) = 5
z * conj(w) = 11-2i
z / w = 2.2-0.4i
```

## Check

```python
check(abs(z / w - (2.2 - 0.4j)) < 1e-12, '11/5 - 2/5 i')
check(abs(z / w * w - z) < 1e-12, 'division undoes multiplication')
print('quotient verified')
```

```text
quotient verified
```

### Answer

$(11 - 2i)/5 = 2.2 - 0.4i$.

## Limits

Division by zero is not defined: the movement "multiply by 0" flattens the plane and cannot be undone.

## Exercises

1. $1/i$?
2. When is $\bar z = z$?

### Solutions

1. $-i$.
2. When $z$ is real.

## Summary

- Conjugation is a mirror; $z\bar z = |z|^2$.
- Dividing undoes the turn and the stretch.
