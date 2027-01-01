# 11.2 The periodogram

**Question.** Which periods hide in a series, including one too weak to see by eye?

**You need:** 11.1. **You get:** the chart that shows at which periods a series moves.

## The idea

The share of the sum of squares carried by the wave $j$ is the **periodogram** (Schuster, 1898):

$$I(f_j) = \frac{n}{4}\left(a_j^2+b_j^2\right) = \frac1n\left|\sum_{t=0}^{n-1}(y_t-\bar y)\,e^{-2\pi i f_j t}\right|^2 \tag{1}$$

The right-hand side is a **discrete Fourier transform**, computed by the **FFT** in $n\log n$ operations instead of $n^2$.

A periodic component of amplitude $A$ gathers in one ordinate, of height about $nA^2/4$: it **grows with the length** of the sample. Noise of variance $\sigma^2$ spreads over all frequencies, at an average height $\sigma^2$, which **does not grow**. A long enough sample makes any true period stand out.

## The picture

The second series holds a wave of period 10 whose amplitude, 0.7, is less than half the standard deviation of the noise (1.5).

```python
import numpy as np
import matplotlib.pyplot as plt

BLUE, ORANGE, GREEN, PURPLE, GRAY = '#2a78d6', '#eb6834', '#1b9e5a', '#8250c4', '#8c8c8c'

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

def column(file, index, dtype=float):
    with open(file) as f:
        return np.array([float(line.split(',')[index]) for line in f.read().split()[1:]], dtype=dtype)

def periodogram(y, hann=False):
    n = len(y)
    w = 0.5 * (1 - np.cos(2 * np.pi * np.arange(n) / n)) if hann else np.ones(n)
    power = np.abs(np.fft.rfft(w * (y - y.mean()))) ** 2 / np.sum(w * w)
    return np.arange(1, n // 2 + 1) / n, power[1:n // 2 + 1]

def daniell(power, m):
    n = len(power)
    def at(j):
        j = abs(j)
        return power[j if j < n else 2 * (n - 1) - j]
    return np.array([np.mean([at(i + k) for k in range(-m, m + 1)]) for i in range(n)])

def arma_spectrum(phi, theta, variance, f):
    z = np.exp(-2j * np.pi * f)
    top, bottom = np.ones(len(f)) + 0j, np.ones(len(f)) + 0j
    for k, t in enumerate(theta):
        top = top + t * z ** (k + 1)
    for k, p in enumerate(phi):
        bottom = bottom - p * z ** (k + 1)
    return variance * np.abs(top) ** 2 / np.abs(bottom) ** 2

y = column('faint.csv', 1)
plt.figure(figsize=(9, 3.6)); plt.plot(np.arange(len(y)), y, color=GRAY, linewidth=1); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The periodogram of both series.

```python
f1, p1 = periodogram(column('waves.csv', 1))
f2, p2 = periodogram(y)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(f1, p1, color=BLUE, linewidth=1.2); plt.title('two waves'); plt.ylabel('power')
plt.subplot(2, 1, 2); plt.plot(f2, p2, color=BLUE, linewidth=1.2); plt.title('faint wave'); plt.xlabel('frequency'); plt.ylabel('power')
plt.tight_layout()
plt.show()
for name, f, p, count in (('two waves', f1, p1, 2), ('faint', f2, p2, 3)):
    for j in np.argsort(-p)[:count]:
        print(f'{name}: period {1 / f[j]:6.2f}  power {p[j]:.1f}')
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
two waves: period  24.00  power 411.2
two waves: period   6.00  power 130.1
faint: period  10.00  power 43.5
faint: period   6.98  power 13.2
faint: period   3.95  power 11.9
```

## Check

The FFT against the plain sum of equation (1), and the expected height of the peak, $nA^2/4 = 300 \times 0.49/4 \approx 37$.

```python
j, n = 30, len(y)
t = np.arange(n)
direct = np.abs(np.sum((y - y.mean()) * np.exp(-2j * np.pi * j * t / n))) ** 2 / n
print(f'period 10: sum {direct:.3f}, FFT {p2[j - 1]:.3f}')
check(abs(direct - p2[j - 1]) < 1e-2, 'sum and FFT agree')
```

```text
period 10: sum 43.459, FFT 43.459
```

### Answer

The periodogram shows periods 24 and 6 in the first series. In the second, where the eye sees only noise, the tallest ordinate is at period **10.00**, with power 43.5, about what the recipe predicts (37) and more than three times the next one (13.2). The FFT and the plain sum agree, also in `Decimal64`.

## Limits

The height of one ordinate is a very noisy number (11.6), and among a hundred ordinates of pure noise some are tall by chance. A peak is a suspicion until it is tested (11.4).

## Exercises

1. The sample becomes four times longer. What happens to the height of the peak and of the noise?
2. Why is the mean removed before the transform?

### Solutions

1. The peak grows about four times; the noise keeps the same average height.
2. It would appear as a huge ordinate at frequency zero and hide the slow waves near it.

## Summary

- The periodogram shows the power at each frequency.
- A true period grows with the sample, noise does not.
