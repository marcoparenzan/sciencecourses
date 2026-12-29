# 15.3 e^(iθ) = cos θ + i sin θ, as motion on a circle

**Question.** What is $e^{i\pi}$?

**You need:** 15.2, 12.3. **You get:** Euler's formula, seen.

## The picture

Add the terms $(i\pi)^k/k!$ as arrows, head to tail. Each is the previous one turned by a quarter.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
sums, term = [0], 1
for k in range(10):
    sums.append(sums[-1] + term)
    term = term * 1j * np.pi / (k + 1)
sums = np.array(sums, dtype=complex)
plt.figure(figsize=(7, 6))
circle()
plt.plot(sums.real, sums.imag, 'o-', color=BLUE, label='partial sums')
plt.plot([-1], [0], 'o', color=BLACK, markersize=10, label='-1')
plt.axis('equal'); plt.xlim(-4.5, 2.5); plt.ylim(-2.5, 3.8); plt.grid(True); plt.legend(loc='center left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A point $z(\theta) = e^{i\theta}$ obeys

$$z' = i z, \qquad z(0) = 1 \tag{1}$$

The velocity is the position turned by a quarter: always at right angles to it, of length 1. So the point runs round the unit circle at unit speed:

$$e^{i\theta} = \cos\theta + i\sin\theta \tag{2}$$

## Compute

```python
z = np.exp(1j * np.pi)
print(f'e^(i pi) = {cx(z, 10)}')
```

```text
e^(i pi) = -1
```

## Check

```python
for th in np.linspace(-7, 7, 29):
    check(abs(np.exp(1j * th) - complex(np.cos(th), np.sin(th))) < 1e-12, 'Euler')
check(abs(z + 1) < 1e-12, 'minus one')
print('half a turn')
```

```text
half a turn
```

### Answer

$e^{i\pi} = -1$: half a turn starting at 1.

## Limits

$\theta$ is in radians: only then is the speed 1.

## Exercises

1. $e^{i\pi/2}$?
2. $\cos\theta$ with exponentials?

### Solutions

1. $i$.
2. $(e^{i\theta} + e^{-i\theta})/2$.

## Summary

- An imaginary exponent is rotation.
