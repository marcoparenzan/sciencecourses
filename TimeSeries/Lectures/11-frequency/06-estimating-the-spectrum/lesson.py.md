# 11.6 Estimating the spectrum

**Question.** More data should give a better picture. Why does the periodogram stay just as ragged?

**You need:** 11.5, 3.8. **You get:** two estimates of a spectrum that are usable.

## The idea

Each ordinate is a sum of two squared terms: its standard deviation is **as large as its mean**, whatever the length of the sample. More data give more ordinates, closer together, not better ones. The periodogram is not a consistent estimate of the spectrum.

Two remedies:

**Smoothing** (Daniell): average the $2m+1$ neighbouring ordinates,

$$\hat S(f_j) = \frac{1}{2m+1}\sum_{k=-m}^{m} I(f_{j+k}) \tag{1}$$

The variance falls by about $2m+1$; peaks become wider. With $m$ growing slowly with $n$ the estimate converges.

**A model**: fit an AR($p$) by Yule-Walker (3.8) and take its spectrum (11.5). Smooth and sharp when the model is right, misleading when $p$ is too small.

## The picture

The periodogram of the **simulated** AR(2) series from the first 128 values and from all 512: more points, the same raggedness.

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

y = column('cycle.csv', 1)
plt.figure(figsize=(9, 6))
for panel, n in ((1, 128), (2, 512)):
    f, p = periodogram(y[:n])
    plt.subplot(2, 1, panel); plt.plot(f, p, color=BLUE, linewidth=1); plt.plot(f, arma_spectrum([1.5, -0.75], [], 1.0, f), color=GRAY, linewidth=1.5); plt.title(f'n = {n}')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Both remedies, with their distance from the true spectrum (mean of the squared difference of the logarithms).

```python
f, p = periodogram(y)
truth = arma_spectrum([1.5, -0.75], [], 1.0, f)
distance = lambda s: np.mean(np.log(s / truth) ** 2)

def yule_walker(y, order):
    c = y - y.mean()
    g = np.array([np.sum(c[k:] * c[:len(c) - k]) for k in range(order + 1)]) / len(c)
    R = np.array([[g[abs(i - j)] for j in range(order)] for i in range(order)])
    phi = np.linalg.solve(R, g[1:])
    return phi, g[0] - phi @ g[1:]

phi, variance = yule_walker(y, 2)
model = arma_spectrum(phi, [], variance, f)
line = f'periodogram {distance(p):.2f}'
for m in (2, 6, 20):
    line += f', Daniell m={m}: {distance(daniell(p, m)):.2f}'
print(line + f', AR(2): {distance(model):.2f}')
plt.figure(figsize=(9, 4.2))
plt.plot(f, truth, color=GRAY, linewidth=2.5); plt.plot(f, daniell(p, 6), color=BLUE, linewidth=1.5); plt.plot(f, model, color=ORANGE, linewidth=1.5)
plt.xlabel('frequency'); plt.ylabel('power')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
periodogram 1.99, Daniell m=2: 0.25, Daniell m=6: 0.11, Daniell m=20: 0.04, AR(2): 0.00
```

## Check

The claim on the variance: over many simulated series, the standard deviation of one ordinate divided by its mean, before and after smoothing with $m = 4$.

```python
rng = np.random.default_rng(8)
raws, smooth = [], []
for i in range(400):
    _, q = periodogram(rng.normal(size=256))
    raws.append(q[40]); smooth.append(np.mean(q[36:45]))
ratio = lambda v: np.std(v) / np.mean(v)
print(f'sd / mean: one ordinate {ratio(np.array(raws)):.2f}, mean of nine {ratio(np.array(smooth)):.2f} (expected 1 and 0.33)')
check(abs(ratio(np.array(raws)) - 1) < 0.2 and abs(ratio(np.array(smooth)) - 1 / 3) < 0.1, 'variance falls with the number of ordinates')
```

```text
sd / mean: one ordinate 1.00, mean of nine 0.35 (expected 1 and 0.33)
```

### Answer

Because more data add ordinates without improving any of them: over 400 simulations the standard deviation of one ordinate is as large as its mean (0.99). Averaging nine brings the ratio to 0.34. On this series the distance from the true spectrum falls from 1.99 for the periodogram to 0.11 with $m = 6$ and 0.04 with $m = 20$. The AR(2) estimate is almost exact (0.00): the data really come from an AR(2), which in practice nobody promises.

## Limits

The choice of $m$ (or of $p$) is a trade between noise and detail, and there is no free choice: show two values. A sharp spectral line is spread by smoothing; look for periods in the raw periodogram and for shapes in the smoothed one.

## Exercises

1. The periodogram of a very long series: is it smoother?
2. Which estimate would show two close peaks better?

### Solutions

1. No: finer, and just as ragged.
2. A smoothing with a small $m$, or the raw periodogram.

## Summary

- The periodogram does not converge.
- Smooth it, or take the spectrum of a fitted model.
