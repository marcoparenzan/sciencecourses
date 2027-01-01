# 11.1 A series as a sum of waves

**Question.** Can any series be written as a sum of regular waves, and what does each wave tell?

**You need:** 1.3, 5.7. **You get:** a series rewritten as cosines and sines.

## The idea

So far a series was looked at **sample after sample**: what does today say about tomorrow. The **frequency domain** asks a different question: how much of the movement happens in slow waves, how much in fast ones.

A wave with **frequency** $f$ (cycles per sample) and **period** $1/f$ is $a\cos 2\pi f t + b\sin 2\pi f t$. Its amplitude is $\sqrt{a^2+b^2}$.

With $n$ samples, take the **Fourier frequencies** $f_j = j/n$. The waves at these frequencies are orthogonal, so each coefficient is found on its own:

$$a_j = \frac{2}{n}\sum_{t=0}^{n-1} y_t\cos 2\pi f_j t, \qquad b_j = \frac{2}{n}\sum_{t=0}^{n-1} y_t\sin 2\pi f_j t \tag{1}$$

and for odd $n$ the series is rebuilt **exactly** from its mean and $(n-1)/2$ waves:

$$y_t = \bar y + \sum_{j=1}^{(n-1)/2}\left(a_j\cos 2\pi f_j t + b_j\sin 2\pi f_j t\right) \tag{2}$$

The sum of squares splits in the same way (Parseval): $\sum (y_t-\bar y)^2 = \frac n2\sum_j (a_j^2+b_j^2)$. The highest frequency, 0.5, is one cycle every two samples: nothing faster can be seen.

## The picture

**Simulated**: two waves (period 24, amplitude 3; period 6, amplitude 1.5) in noise. 239 samples, to have an odd number.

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

y = column('waves.csv', 1)[:239]
plt.figure(figsize=(9, 3.6)); plt.plot(np.arange(len(y)), y, color=GRAY, linewidth=1); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Equation (1) at every Fourier frequency, then the amplitude against the frequency.

```python
def waves(y):
    n = len(y)
    half = (n - 1) // 2
    t = np.arange(n)
    a = np.array([2 / n * np.sum(y * np.cos(2 * np.pi * (j * t % n) / n)) for j in range(1, half + 1)])
    b = np.array([2 / n * np.sum(y * np.sin(2 * np.pi * (j * t % n) / n)) for j in range(1, half + 1)])
    return a, b

a, b = waves(y)
amplitude = np.sqrt(a * a + b * b)
frequency = np.arange(1, len(a) + 1) / len(y)
plt.figure(figsize=(9, 3.6)); plt.bar(frequency, amplitude, color=BLUE, width=0.003); plt.xlabel('frequency, cycles per sample'); plt.ylabel('amplitude')
plt.show()
for j in np.argsort(-amplitude)[:3]:
    print(f'period {1 / frequency[j]:6.2f}  amplitude {amplitude[j]:.2f}')
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
period  23.90  amplitude 2.60
period   5.98  amplitude 1.43
period  10.86  amplitude 0.55
```

## Check

Rebuild the series with equation (2), and compare the two sides of Parseval. Then the same check in a decimal type.

```python
t = np.arange(len(y))
rebuilt = y.mean() + sum(a[j - 1] * np.cos(2 * np.pi * (j * t % len(y)) / len(y)) + b[j - 1] * np.sin(2 * np.pi * (j * t % len(y)) / len(y)) for j in range(1, len(a) + 1))
worst = np.max(np.abs(rebuilt - y))
squares, from_waves = np.sum((y - y.mean()) ** 2), len(y) / 2 * np.sum(a * a + b * b)
print(f'largest error {worst:.1e}; sum of squares {squares:.2f}, from the waves {from_waves:.2f}')
check(worst < 1e-2, 'the waves rebuild the series')
```

```text
largest error 1.2e-13; sum of squares 2003.70, from the waves 2003.70
```

### Answer

Yes. Here 119 waves and the mean rebuild the 239 values to within rounding, and their squares add up to the same 2003.70. Two waves stand out, at periods 23.9 and 5.98 with amplitudes 2.60 and 1.43: the recipe used 24 and 6, with 3 and 1.5. With 239 samples no Fourier frequency is exactly 1/24, and the noise moves the amplitudes. All the others are small.

## Limits

The Fourier frequencies depend on the length of the sample: a period that does not divide $n$ is shared between neighbouring waves (11.3). An exact rebuilding is a change of coordinates, not a model: it has as many numbers as the data.

## Exercises

1. Which frequency and period has the wave $j = 5$ with $n = 240$?
2. Why can a period of 1.5 samples not be seen?

### Solutions

1. $f = 5/240$, a period of 48 samples.
2. It is faster than one cycle every two samples, so it appears as a slower wave (11.3).

## Summary

- A series is a sum of waves at the Fourier frequencies.
- The sum of squares splits among the waves.
