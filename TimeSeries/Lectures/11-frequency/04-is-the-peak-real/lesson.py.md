# 11.4 Is the peak real?

**Question.** The periodogram has a tallest ordinate. Is it a period, or the tallest of many accidents?

**You need:** 11.2, 3.3. **You get:** a test for a hidden period and for white noise.

## The idea

In Gaussian white noise the ordinates are nearly independent, each with an exponential distribution. The tallest of $m$ of them is therefore much taller than the average. **Fisher's g** (1929) measures its share:

$$g = \frac{\max_j I(f_j)}{\sum_j I(f_j)}, \qquad P(g > x) = \sum_{k=1}^{\lfloor 1/x\rfloor} (-1)^{k-1}\binom{m}{k}(1-kx)^{m-1} \tag{1}$$

A small probability says that noise alone would rarely give such a peak.

A second view looks at all frequencies together. The **cumulative periodogram** $C_j = \sum_{i\le j} I(f_i) \big/ \sum_i I(f_i)$ of white noise follows the straight line $2f$, and stays within about $1.36/\sqrt m$ of it 95 times out of 100.

## The picture

The cumulative periodogram of pure noise and of the series with the faint wave.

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

plt.figure(figsize=(9, 4))
for panel, name in ((1, 'noise'), (2, 'faint')):
    f, p = periodogram(column(name + '.csv', 1))
    band = 1.36 / np.sqrt(len(p))
    plt.subplot(1, 2, panel); plt.plot(f, np.cumsum(p) / p.sum(), color=BLUE, linewidth=1.5)
    plt.plot(f, 2 * f + band, '--', color=GRAY); plt.plot(f, 2 * f - band, '--', color=GRAY)
    plt.title('noise' if panel == 1 else 'faint wave'); plt.xlabel('frequency')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Fisher's test on both series.

```python
def fisher(p):
    m = len(p) - 1
    g = np.max(p[:m]) / np.sum(p[:m])
    total, log_choose = 0.0, 0.0
    for k in range(1, m + 1):
        if 1 - k * g <= 0:
            break
        log_choose += np.log((m - k + 1) / k)
        term = np.exp(log_choose + (m - 1) * np.log(1 - k * g))
        total += term if k % 2 == 1 else -term
        if term < 1e-15:
            break
        if term > 1e12:
            total = 1.0
            break
    return g, min(max(total, 0.0), 1.0), int(np.argmax(p[:m]))

for name in ('noise', 'faint'):
    f, p = periodogram(column(name + '.csv', 1))
    g, probability, j = fisher(p)
    distance = np.max(np.abs(np.cumsum(p) / p.sum() - 2 * f))
    print(f'{name:6} g = {g:.3f}, probability {probability:.4f}, period {1 / f[j]:.2f}; cumulative distance {distance:.3f} (band {1.36 / np.sqrt(len(p)):.3f})')
```

```text
noise  g = 0.023, probability 0.5935, period 23.81; cumulative distance 0.037 (band 0.086)
faint  g = 0.110, probability 0.0000, period 10.00; cumulative distance 0.099 (band 0.111)
```

## Check

Simulate white noise many times and count how often $g$ is larger than the value found: the share must agree with the formula.

```python
rng = np.random.default_rng(5)
threshold, formula, _ = fisher(periodogram(column('noise.csv', 1))[1])
above, trials = 0, 1000
for i in range(trials):
    above += fisher(periodogram(rng.normal(size=500))[1])[0] > threshold
print(f'formula {formula:.2f}, simulation {above / trials:.2f}')
check(abs(above / trials - formula) < 0.08, 'the simulation agrees')
```

```text
formula 0.59, simulation 0.58
```

### Answer

The test tells them apart. In pure noise the tallest ordinate holds 2.3 % of the total and noise alone would do as much 59 % of the time (a simulation gives 60 %). In the series with the faint wave it holds 11 %, with a probability below 0.0001. The cumulative periodogram is less sharp: its distance, 0.099, stays **inside** the band of 0.111. A test made for one peak sees one peak better.

## Limits

Fisher's test looks for one sharp period in noise that is white. If the series has memory, its spectrum is not flat and broad humps pass for periods: model the memory first (7.7) and test the residuals.

## Exercises

1. Why is a probability computed for the tallest ordinate different from one for an ordinate chosen in advance?
2. An AR(1) with positive $\phi$: where does its cumulative periodogram go?

### Solutions

1. The tallest was chosen after looking: it had $m$ chances to be large.
2. Above the straight line: too much of its power is at low frequencies.

## Summary

- Fisher's g tests the tallest peak.
- The cumulative periodogram tests whiteness at all frequencies.
