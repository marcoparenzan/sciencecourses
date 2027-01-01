# 11.7 What filters do

**Question.** A moving average "removes the season", differencing "removes the trend". What else do they remove or add?

**You need:** 11.5, 3.5, 5.1. **You get:** moving average and differencing seen in frequency.

## The idea

A **linear filter** $x_t = \sum_k w_k y_{t-k}$ multiplies the spectrum by its **squared gain**:

$$S_x(f) = |H(f)|^2\, S_y(f), \qquad H(f) = \sum_k w_k e^{-2\pi i f k} \tag{1}$$

Every filter is a rule on which frequencies pass.

| Filter | $\lvert H(f)\rvert^2$ | Effect |
|---|---|---|
| Moving average of $m$ | $\left(\dfrac{\sin \pi f m}{m\sin\pi f}\right)^2$ | low-pass; zero at $f = k/m$ |
| Difference $1-B$ | $4\sin^2 \pi f$ | high-pass; zero at $0$, **times 4** at $0.5$ |
| Seasonal difference $1-B^m$ | $4\sin^2 \pi f m$ | zero at $0$ and at every $k/m$ |

## The picture

The three gains, for $m = 12$.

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

f = (np.arange(500) + 1) / 1000.0
gains = (('moving average of 12', (np.sin(np.pi * f * 12) / (12 * np.sin(np.pi * f))) ** 2),
         ('difference', 4 * np.sin(np.pi * f) ** 2),
         ('seasonal difference, 12', 4 * np.sin(np.pi * f * 12) ** 2))
plt.figure(figsize=(9, 7.5))
for i, (name, gain) in enumerate(gains):
    plt.subplot(3, 1, i + 1); plt.plot(f, gain, color=BLUE, linewidth=1.5); plt.title(name)
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Twelve years of **simulated** monthly values, and what is left after a seasonal difference.

```python
y = column('season.csv', 1)
d = y[12:] - y[:-12]
f1, before = periodogram(y)
f2, after = periodogram(d)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(f1, before, color=BLUE, linewidth=1.2); plt.title('series: trend at low frequency, season at 1/12')
plt.subplot(2, 1, 2); plt.plot(f2, after, color=ORANGE, linewidth=1.2); plt.title('after the seasonal difference'); plt.xlabel('frequency')
plt.tight_layout()
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

## Check

Equation (1) on a pure wave: the ratio of the amplitudes after and before a filter must be the gain.

```python
wave = np.cos(2 * np.pi * (np.arange(72) % 12) / 12)
average = (wave[3:] + wave[2:-1] + wave[1:-2] + wave[:-3]) / 4
measured = np.sum(average[:60] ** 2) / np.sum(wave[:60] ** 2)
gain = (np.sin(4 * np.pi / 12) / (4 * np.sin(np.pi / 12))) ** 2
print(f'squared gain: measured {measured:.4f}, formula {gain:.4f}')
check(abs(measured - gain) < 1e-3, 'measured gain is the formula')
```

```text
squared gain: measured 0.6998, formula 0.6998
```

### Answer

Each filter keeps some frequencies and removes others. The seasonal difference removes the peaks at 1/12 and its multiples together with most of the trend, and lifts the frequencies in between up to four times. The measured gain of a 4-point average on a wave of period 12 is 0.6998, the same as the formula.

## Limits

A filter changes the memory of the noise too: differencing white noise gives an MA(1) with $\theta=-1$, and a moving average creates slow waves that were not in the data (Slutsky, 1927). Do not look for cycles in a smoothed series.

## Exercises

1. By how much does one difference multiply the variance of white noise?
2. Which frequencies does the average of 7 daily values remove completely?

### Solutions

1. By 2: $\mathrm{Var}(e_t - e_{t-1}) = 2\sigma^2$.
2. $f = 1/7, 2/7, 3/7$: the weekly cycle and its harmonics.

## Summary

- A filter multiplies the spectrum by its squared gain.
- Averaging passes slow waves, differencing fast ones.
