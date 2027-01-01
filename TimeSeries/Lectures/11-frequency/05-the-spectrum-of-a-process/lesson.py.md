# 11.5 The spectrum of a process

**Question.** A series has cycles of irregular length, with no fixed period. What does it look like in frequency?

**You need:** 11.2, 3.7, 7.1. **You get:** the shape of AR and MA models in frequency.

## The idea

A model has a spectrum too: the **spectral density**, the average of the periodogram over all the series the model can produce. It is the Fourier transform of the autocovariances,

$$S(f) = \gamma_0 + 2\sum_{k\ge1}\gamma_k\cos 2\pi f k \tag{1}$$

so it holds the same information as the ACF, seen from another side. For an ARMA with noise variance $\sigma^2$

$$S(f) = \sigma^2\,\frac{\left|1+\sum_j\theta_j e^{-2\pi i f j}\right|^2}{\left|1-\sum_i\phi_i e^{-2\pi i f i}\right|^2} \tag{2}$$

- White noise is **flat**.
- AR(1) with $\phi>0$ piles power at **low** frequencies; with $\phi<0$ at high ones.
- AR(2) can have a **broad peak**: a cycle that keeps changing length. For $\phi_2<0$ it is at $\cos 2\pi f^* = \phi_1(\phi_2-1)/(4\phi_2)$.

## The picture

Four models, four shapes.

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

f = np.arange(251) / 500.0
models = (('AR(1) 0.8', [0.8], []), ('AR(1) -0.8', [-0.8], []), ('MA(1) 0.8', [], [0.8]), ('AR(2) 1.5, -0.75', [1.5, -0.75], []))
plt.figure(figsize=(9, 6))
for i, (name, phi, theta) in enumerate(models):
    plt.subplot(2, 2, i + 1); plt.plot(f, arma_spectrum(phi, theta, 1.0, f), color=BLUE, linewidth=1.5); plt.title(name)
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

A **simulated** AR(2) series: its periodogram, and the spectrum of the model that made it.

```python
peak = np.arccos(1.5 * (-0.75 - 1) / (4 * -0.75)) / (2 * np.pi)
print(f'peak at frequency {peak:.4f}, period {1 / peak:.1f}, height {arma_spectrum([1.5, -0.75], [], 1.0, np.array([peak]))[0]:.1f}')
f, p = periodogram(column('cycle.csv', 1))
plt.figure(figsize=(9, 4))
plt.plot(f, p, color=GRAY, linewidth=1); plt.plot(f, arma_spectrum([1.5, -0.75], [], 1.0, f), color=BLUE, linewidth=2)
plt.xlabel('frequency'); plt.ylabel('power')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
peak at frequency 0.0804, period 12.4, height 64.0
```

## Check

The average of the spectrum over all frequencies is the variance of the series: compare equation (2) with the variance of an AR(2), $\gamma_0 = \dfrac{(1-\phi_2)\,\sigma^2}{(1+\phi_2)\left((1-\phi_2)^2-\phi_1^2\right)}$.

```python
grid = (np.arange(2000) + 0.5) / 4000.0
average = arma_spectrum([1.5, -0.75], [], 1.0, grid).mean()
exact = 1.75 / (0.25 * (1.75 ** 2 - 1.5 ** 2))
print(f'average of the spectrum {average:.3f}, variance by the formula {exact:.3f}')
check(abs(average - exact) < 1e-6, 'the area is the variance')
```

```text
average of the spectrum 8.615, variance by the formula 8.615
```

### Answer

Like a broad hill, not a spike. This AR(2) has its peak at frequency 0.0804, a period of about 12.4 samples, with power spread around it: cycles of varying length. The area under the spectrum equals the variance, 8.615, by both computations.

## Limits

Equation (2) needs a stationary model. With a unit root the spectrum grows without bound near frequency zero: difference first.

## Exercises

1. Which frequency has the largest power in an AR(1) with $\phi = -0.8$?
2. Where does $1 + B$ (an MA(1) with $\theta = 1$) have no power at all?

### Solutions

1. 0.5, the fastest.
2. At $f = 0.5$: the gain of $1+B$ there is zero.

## Summary

- A model has a spectrum, the ACF in another form.
- A broad peak means cycles without a fixed period.
