# 19.6 Circulant matrices and convolution

**Question.** What are the eigenvectors of a matrix that averages each sample with its neighbours, round a circle?

**You need:** 19.4, 13.1. **You get:** one basis for all shift-invariant maps.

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
n = 32
C = np.zeros((n, n))
for i in range(n):
    C[i, i] = 0.5; C[i, (i + 1) % n] = 0.25; C[i, (i + n - 1) % n] = 0.25
k = np.arange(n)
wave = np.cos(2 * np.pi * 3 * k / n)
plt.figure(figsize=(8, 4))
plt.plot(k, wave, 'o-', color=BLUE, label='a wave')
plt.plot(k, C @ wave, 'o-', color=ORANGE, label='averaged: same shape, smaller')
plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A **circulant** matrix applies the same weights at every position: $Cx = c \circledast x$. Every circulant has the Fourier waves as eigenvectors, with

$$\lambda = Fc \tag{1}$$

so convolution becomes multiplication: $F(c \circledast x) = (Fc)\odot(Fx)$.

## Compute

```python
c = C[:, 0]
lam = np.fft.fft(c)
print(f'eigenvalues at frequencies 0, 3, 16: {cx(lam[0])}, {cx(lam[3])}, {cx(lam[16])}')
```

```text
eigenvalues at frequencies 0, 3, 16: 1, 0.9157, 0
```

## Check

```python
rng = np.random.default_rng(7)
x = rng.standard_normal(n)
left = np.fft.fft(C @ x)
right = lam * np.fft.fft(x)
check(np.abs(left - right).max() < 1e-9, 'convolution theorem')
for f in range(n):
    check(abs(lam[f] - (0.5 + 0.5 * np.cos(2 * np.pi * f / n))) < 1e-9, 'eigenvalue formula')
print('waves are the eigenvectors')
```

```text
waves are the eigenvectors
```

### Answer

The Fourier waves, with eigenvalues $\tfrac12 + \tfrac12\cos(2\pi f/n)$.

## Limits

A filter on a signal with ends is not circulant: wrapping round must be avoided by padding.

## Exercises

1. Do two circulants commute?
2. Which frequency is removed completely?

### Solutions

1. Yes: same eigenvectors (14.9).
2. $n/2$.

## Summary

- Shift-invariant maps are diagonal in the Fourier basis.
