# 11.3 Two traps: aliasing and leakage

**Question.** Can a periodogram show a period that does not exist?

**You need:** 11.2, 1.12. **You get:** two ways a periodogram misleads, and what to do.

## The idea

**Aliasing.** Sampling can only show frequencies up to 0.5 cycles per sample, the **Nyquist** frequency. A faster wave is not lost: it appears disguised as a slow one,

$$\cos 2\pi f t = \cos 2\pi (1-f) t \quad\text{for every whole } t \tag{1}$$

Once the samples are taken nothing can tell the two apart. The remedy comes **before** sampling: sample faster, or average (filter) the signal before picking values.

**Leakage.** The Fourier frequencies are $j/n$. A wave whose frequency falls **between** two of them spreads its power over many ordinates, because the sample cuts it in the middle of a cycle. A **taper** softens the two ends; the Hann window is

$$w_t = \tfrac12\left(1-\cos\frac{2\pi t}{n}\right) \tag{2}$$

It lowers the far leakage greatly and widens the main peak a little.

## The picture

A wave of 0.9 cycles per sample, and the wave of 0.1 that passes through the same samples.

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

fine = np.arange(801) / 40.0
whole = np.arange(21)
plt.figure(figsize=(9, 3.6))
plt.plot(fine, np.cos(2 * np.pi * 0.9 * fine), color=GRAY, linewidth=1)
plt.plot(fine, np.cos(2 * np.pi * 0.1 * fine), color=ORANGE, linewidth=1.5)
plt.bar(whole, np.cos(2 * np.pi * 0.9 * whole), color=BLUE, width=0.12)
plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

A strong wave that does not fit the sample (10.5 cycles in 100 values) and a wave a hundred times weaker in amplitude at frequency 0.3. Periodogram without and with the Hann window, on a logarithmic scale.

```python
t = np.arange(100)
two = np.cos(2 * np.pi * 0.105 * t) + 0.01 * np.cos(2 * np.pi * 0.3 * t)
f, plain = periodogram(two)
_, tapered = periodogram(two, True)
print(f'weak wave over its neighbourhood: plain {plain[29] / plain[24]:.1f}, Hann {tapered[29] / tapered[24]:.1f}')
plt.figure(figsize=(9, 4.2))
plt.plot(f, np.log10(plain + 1e-12), color=BLUE, linewidth=1.2)
plt.plot(f, np.log10(tapered + 1e-12), color=ORANGE, linewidth=1.5)
plt.xlabel('frequency'); plt.ylabel('log10 power')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
weak wave over its neighbourhood: plain 1.2, Hann 8176.6
```

## Check

Equation (1), sample by sample.

```python
t = np.arange(1000)
worst = np.max(np.abs(np.cos(2 * np.pi * 0.9 * t) - np.cos(2 * np.pi * 0.1 * t)))
print(f'largest difference between the two sampled waves: {worst:.1e}')
check(worst < 1e-9, 'the samples are the same')
```

```text
largest difference between the two sampled waves: 6.5e-13
```

### Answer

Yes. A wave of 0.9 cycles per sample gives **exactly** the samples of a wave of 0.1. The second trap hides real periods: next to a strong wave that does not fit the sample, a weak one stands only 1.2 times above its neighbourhood; after the Hann window it stands about 8000 times above.

## Limits

A taper throws away part of the information at the two ends. No window separates two periods closer than about $1/n$: only a longer sample does.

## Exercises

1. A machine vibrates at 70 Hz and is sampled at 100 Hz. At which frequency does the peak appear?
2. Meter readings are taken every day at noon. What happens to the daily cycle?

### Solutions

1. At $100 - 70 = 30$ Hz.
2. It disappears: every sample is taken at the same phase, so the cycle is folded onto frequency zero.

## Summary

- Waves faster than half the sampling rate pose as slow ones.
- A taper reduces leakage; only length improves resolution.
