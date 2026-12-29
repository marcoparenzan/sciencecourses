# 15.4 The polar form r·e^(iθ)

**Question.** What is $(1+i)^{20}$?

**You need:** 15.3, 12.6. **You get:** the form in which products are easy.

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
powers = np.array([a ** k for k in range(9)])
plt.figure(figsize=(6, 6))
plt.plot(powers.real, powers.imag, 'o-', color=BLUE, label='powers of 1+i')
plt.axis('equal'); plt.grid(True); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$z = r e^{i\theta}, \qquad r = |z|,\ \theta = \arg z \tag{1}$$

$$z_1 z_2 = r_1 r_2 e^{i(\theta_1+\theta_2)}, \qquad z^n = r^n e^{in\theta} \tag{2}$$

Here $1+i = \sqrt2 e^{i\pi/4}$, so $(1+i)^{20} = 2^{10}e^{5\pi i} = -1024$.

## Compute

```python
polar = abs(a) ** 20 * np.exp(1j * 20 * np.angle(a))
print(f'r = {num(abs(a))}, theta = {num(np.degrees(np.angle(a)))} degrees')
print(f'(1+i)^20 = {cx(polar, 6)}')
```

```text
r = 1.4142, theta = 45 degrees
(1+i)^20 = -1024
```

## Check

```python
product = 1
for k in range(20):
    product *= a
check(product == -1024, 'twenty products')
check(abs(polar - product) < 1e-9, 'polar form agrees')
print('-1024')
```

```text
-1024
```

### Answer

$-1024$.

## Limits

Sums are not easy in polar form: convert to $a+bi$ to add.

## Exercises

1. $\ln$ of $-1$?
2. Is it unique?

### Solutions

1. $i\pi$.
2. No: add any multiple of $2\pi i$.

## Summary

- Polar form turns products into sums of angles.
