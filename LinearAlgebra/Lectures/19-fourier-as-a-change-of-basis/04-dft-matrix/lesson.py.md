# 19.4 The discrete Fourier transform matrix

**Question.** Which frequencies are in a signal of 16 samples?

**You need:** 19.3, 8.4. **You get:** the transform as a change of basis.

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
def stems(x, y, color=BLUE):
    """A vertical line with a dot on top for each sample."""
    for a, b in zip(x, y):
        plt.plot([a, a], [0, b], color=color)
    plt.plot(x, y, 'o', color=color)
```

```python
n = 16
t = np.arange(n)
x = np.cos(2 * np.pi * 2 * t / n) + 0.5 * np.sin(2 * np.pi * 5 * t / n)
F = np.fft.fft(np.eye(n))
X = F @ x
plt.figure(figsize=(9, 5.5))
plt.subplot(2, 1, 1); stems(t, x, BLUE); plt.title('samples: standard basis')
plt.subplot(2, 1, 2); stems(t, np.abs(X), ORANGE); plt.title('|coordinates| in the Fourier basis')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$X = Fx, \qquad F_{jk} = e^{-2\pi ijk/n}, \qquad F^\dagger F = nI \tag{1}$$

so $x = \frac1n F^\dagger X$. Up to $\sqrt n$, $F$ is unitary: the energy is kept,

$$\sum|x_k|^2 = \frac1n\sum|X_j|^2 \tag{2}$$

## Compute

```python
for j in range(n):
    if abs(X[j]) > 1e-9:
        print(f'frequency {j}: {cx(X[j], 2)}')
```

```text
frequency 2: 8
frequency 5: -4i
frequency 11: 4i
frequency 14: 8
```

## Check

```python
check([j for j in range(n) if abs(X[j]) > 1e-9] == [2, 5, 11, 14], 'frequencies')
check(np.linalg.norm(X - np.fft.fft(x)) < 1e-9, 'same as the library transform')
check(abs(np.sum(x * x) - np.linalg.norm(X) ** 2 / n) < 1e-9, 'energy')
print('2 and 5, with their mirrors')
```

```text
2 and 5, with their mirrors
```

### Answer

Frequencies 2 and 5 (and their mirrors 14 and 11).

## Limits

A frequency that does not fit a whole number of periods leaks into all coefficients.

## Exercises

1. $X_0$ is what?
2. For a real signal, $X_{n-j}$?

### Solutions

1. The sum of the samples.
2. $\overline{X_j}$.

## Summary

- The DFT is one matrix: coordinates in the basis of waves.
