# 24.2 The Schrödinger equation for two levels

**Question.** A system has two states of the same energy, coupled with strength $\Omega$. It starts in the first: where is it at time $t$?

**You need:** 24.1, 15.6. **You get:** the equation of motion.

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
t = np.linspace(0, 2 * np.pi, 300)
plt.figure(figsize=(8, 4.5))
plt.plot(t, np.cos(t) ** 2, color=BLUE, linewidth=2, label='in state 0')
plt.plot(t, np.sin(t) ** 2, color=ORANGE, linewidth=2, label='in state 1')
plt.xlabel('Ω t'); plt.ylabel('probability'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$i\hbar\,\frac{d}{dt}|\psi\rangle = H|\psi\rangle \tag{1}$$

$H$ is Hermitian, the energy. With $\hbar = 1$ and $H = \Omega X$: $\psi(t) = (\cos\Omega t, -i\sin\Omega t)$.

## Compute

```python
from scipy.linalg import expm
H = np.array([[0, 1], [1, 0]])
time = 1
start = np.array([1, 0])
psi = expm(-1j * time * H) @ start
print(f'psi(1) = {cx(psi)}')
print(f'probabilities {show(np.abs(psi) ** 2, 4)}')
```

```text
psi(1) = [0.5403  -0.8415i]
probabilities [0.2919 0.7081]
```

## Check

```python
check(abs(psi[0] - np.cos(1)) < 1e-12 and abs(psi[1] + 1j * np.sin(1)) < 1e-12, 'cos, -i sin')
h = 1e-5
later = expm(-1j * (time + h) * H) @ start
rate = 1j * (later - psi) / h
check(np.abs(rate - H @ psi).max() < 1e-4, 'equation (1)')
print('oscillation between the two states')
```

```text
oscillation between the two states
```

### Answer

In the first with probability $\cos^2\Omega t$, in the second with $\sin^2\Omega t$.

## Limits

$H$ is taken constant; a time-dependent $H$ needs a product of many short steps.

## Exercises

1. When is the transfer complete?
2. Why is the factor $i$ essential?

### Solutions

1. At $t = \pi/2\Omega$.
2. It makes $-iH$ anti-Hermitian, so evolution is unitary.

## Summary

- Schrödinger: $i\hbar\,\dot\psi = H\psi$, a linear system like 15.6.
