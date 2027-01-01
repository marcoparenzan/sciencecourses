# 3.2 Autocorrelation

**Question.** How much memory does a series have, and at which distances?

**You need:** 3.1. **You get:** the correlogram and its error bars.

## The idea

The **autocovariance** and **autocorrelation** at lag $k$ are estimated by

$$c_k = \frac1n\sum_{t=k+1}^{n}(y_t-\bar y)(y_{t-k}-\bar y), \qquad r_k = \frac{c_k}{c_0} \tag{1}$$

The plot of $r_k$ against $k$ is the **correlogram**. Note the divisor $n$ although there are only $n-k$ terms: it shrinks the far lags a little, and in return the resulting matrix of autocovariances is always a legitimate one (lesson 3.8 needs that).

What to read:

- a slow decay: a trend or a walk;
- peaks at $m, 2m, \dots$: a season of length $m$;
- one or two large values then nothing: short memory.

For white noise each $r_k$ is about normal with variance $1/n$: values inside $\pm 1.96/\sqrt n$ are compatible with no memory. Among 40 lags, about two fall outside by chance.

## The picture

Correlograms of a **simulated** AR series, of the **simulated** daily energy and of noise.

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

def acf(v, lags):
    c = v - v.mean()
    return np.array([np.sum(c[k:] * c[:len(c) - k]) / np.sum(c * c) for k in range(lags + 1)])

def ljung_box(v, h):
    r, n = acf(v, h)[1:], len(v)
    return n * (n + 2) * np.sum(r ** 2 / (n - np.arange(1, h + 1)))

def ols(x, y):
    return np.linalg.lstsq(x, y, rcond=None)[0]

def lagged(v, p):
    return np.array([np.concatenate(([1.0], v[t - p:t][::-1])) for t in range(p, len(v))]), v[p:]

ar, energy, noise = column('ar2.csv', 1), column('energy.csv', 1), column('noise.csv', 1)
lags = np.arange(1, 31)
plt.figure(figsize=(9, 8))
for i, (name, v) in enumerate((('AR', ar), ('energy', energy), ('noise', noise))):
    limit = 1.96 / np.sqrt(len(v))
    plt.subplot(3, 1, i + 1); plt.bar(lags, acf(v, 30)[1:], width=0.4, color=BLUE)
    plt.plot(lags, np.full(30, limit), '--', color=GRAY); plt.plot(lags, np.full(30, -limit), '--', color=GRAY); plt.title(name); plt.xlabel('lag')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, v, at in (('AR', ar, (1, 2, 5)), ('energy', energy, (1, 7, 14)), ('noise', noise, (1, 2, 5))):
    r = acf(v, max(at))
    print(f'{name:<7} ' + '  '.join(f'r{k} = {r[k]:.3f}' for k in at))
```

```text
AR      r1 = 0.787  r2 = 0.452  r5 = -0.088
energy  r1 = 0.546  r7 = 0.946  r14 = 0.931
noise   r1 = -0.019  r2 = -0.009  r5 = 0.045
```

## Check

$r_0 = 1$, and every $r_k$ lies between $-1$ and $1$.

```python
every = acf(energy, 200)
check(every[0] == 1 and np.all(np.abs(every) <= 1), 'bounded')
print(f'largest of noise lags 1..30: {np.abs(acf(noise, 30)[1:]).max():.3f}; band {1.96 / np.sqrt(len(noise)):.3f}')
```

```text
largest of noise lags 1..30: 0.079; band 0.088
```

### Answer

As much as the correlogram shows. The AR series remembers the last step ($r_1 = 0.787$, $r_2 = 0.452$) and then little. The energy series remembers the same weekday: $r_7 = 0.946$ against $r_1 = 0.546$. The noise stays inside the band, its largest value 0.079 against 0.088.

## Limits

With a trend or a season, the correlogram mostly shows the trend or the season. Remove them first to see the rest (3.5).

## Exercises

1. Why does the energy series have $r_7$ larger than $r_1$?
2. How does the band change with four times more data?

### Solutions

1. Seven days back is the same weekday; one day back can be a weekend against a weekday.
2. It halves.

## Summary

- $r_k$ measures straight-line memory at distance $k$.
- The shape of the correlogram suggests the model.
