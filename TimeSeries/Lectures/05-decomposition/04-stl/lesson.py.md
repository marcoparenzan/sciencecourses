# 5.4 STL

**Question.** What if the shape of the season drifts over the years?

**You need:** 5.3, 5.2. **You get:** a season that may change slowly.

## The idea

**STL**, seasonal and trend decomposition using LOESS (Cleveland and others, 1990), alternates two smoothings:

1. subtract the current trend;
2. smooth **each position of the cycle** as its own series (all Januaries, all Februaries …) with LOESS of span $n_s$;
3. remove from that the slow level that leaked in, which leaves the season;
4. subtract the season and smooth the rest with LOESS: the new trend.

A small $n_s$ lets the season change quickly; a very large one keeps it almost fixed, as in the classical method. Unlike 5.2 it gives values at both ends.

## The picture

STL of the **simulated** daily energy with period 7.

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

def loess(y, span, x, weights=None):
    """Local line through the span nearest points, tricube weights."""
    n = len(y)
    q = min(span, n)
    lo = min(max(int(np.round(x)) - (q - 1) // 2, 0), n - q)
    h = max(x - lo, lo + q - 1 - x)
    if span > n:
        h += (span - n) / 2
    h = h / 0.999
    xi = np.arange(lo, lo + q) - x
    w = np.where(np.abs(xi) < h, (1 - (np.abs(xi) / h) ** 3) ** 3, 0.0)
    if weights is not None:
        w = w * weights[lo:lo + q]
    sw = w.sum()
    if sw <= 0:
        return y[min(max(int(np.round(x)), 0), n - 1)]
    v = y[lo:lo + q]
    mx, my = np.sum(w * xi) / sw, np.sum(w * v) / sw
    var = np.sum(w * xi * xi) / sw - mx * mx
    slope = (np.sum(w * xi * v) / sw - mx * my) / var if var > 1e-12 else 0.0
    return my - slope * mx

def moving(x, w):
    return np.array([x[i:i + w].mean() for i in range(len(x) - w + 1)])

def odd(value):
    n = int(np.ceil(value))
    return n + 1 if n % 2 == 0 else n

def stl(y, m, ns=7, robust=0):
    n = len(y)
    nt, nl = odd(1.5 * m / (1 - 1.5 / ns)), odd(m)
    trend, seasonal, weights = np.zeros(n), np.zeros(n), np.ones(n)
    for outer in range(robust + 1):
        for inner in range(2):
            detrended = y - trend
            cycle = np.zeros(n + 2 * m)
            for j in range(m):
                sub, w = detrended[j::m], weights[j::m]
                for i in range(-1, len(sub) + 1):
                    cycle[j + (i + 1) * m] = loess(sub, ns, i, w)
            smooth = moving(moving(moving(cycle, m), m), 3)
            low = np.array([loess(smooth, nl, t) for t in range(n)])
            seasonal = cycle[m:m + n] - low
            rest = y - seasonal
            trend = np.array([loess(rest, nt, t, weights) for t in range(n)])
        if outer < robust:
            a = np.abs(y - trend - seasonal)
            u = a / (6 * np.median(a))
            weights = np.where(u < 1, (1 - u * u) ** 2, 0.0)
    return trend, seasonal, y - trend - seasonal

def centred(v, m):
    half = m // 2
    out = np.full(len(v), np.nan)
    for t in range(half, len(v) - half):
        if m % 2 == 1:
            out[t] = v[t - half:t + half + 1].mean()
        else:
            out[t] = (0.5 * v[t - half] + v[t - half + 1:t + half].sum() + 0.5 * v[t + half]) / m
    return out

def panels(x, parts):
    plt.figure(figsize=(9, 2.2 * len(parts)))
    for i, (name, values, color) in enumerate(parts):
        plt.subplot(len(parts), 1, i + 1); plt.plot(x, values, color=color, linewidth=1); plt.title(name)
    plt.tight_layout()
    plt.show()

y, t = column('energy.csv', 1), np.arange(728)
trend, season, rest = stl(y, 7, 13)
panels(t, (('data', y, GRAY), ('trend', trend, BLUE), ('season', season, GREEN), ('remainder', rest, ORANGE)))
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

On the monthly series: what the span of the season does.

```python
monthly = column('season.csv', 1)
for span in (7, 13, 101):
    tr, se, re = stl(monthly, 12, span)
    july = se[6::12]
    print(f'span {span:3}: remainder RMS {np.sqrt(np.mean(re ** 2)):.2f}; July from {july.min():.1f} to {july.max():.1f} over the years')
```

```text
span   7: remainder RMS 2.17; July from 23.1 to 26.2 over the years
span  13: remainder RMS 2.52; July from 22.7 to 25.2 over the years
span 101: remainder RMS 2.60; July from 23.4 to 25.7 over the years
```

## Check

A line plus a fixed season must leave no remainder.

```python
shape = np.array([-3.0, 1.0, 4.0, -2.0])
exact = 10 + 0.5 * np.arange(48) + shape[np.arange(48) % 4]
remainder = stl(exact, 4, 101)[2]
print(f'largest remainder {np.max(np.abs(remainder)):.1e}')
check(np.max(np.abs(remainder)) < 1e-6, 'exact')
```

```text
largest remainder 1.3e-14
```

### Answer

STL lets it. A seasonal span of 7 lets July range from 23.1 to 26.2 and leaves a smaller remainder (2.17) than 13 or 101 (2.52, 2.60). The series was built with a **fixed** season, so that movement is noise taken for change.

## Limits

Additive only (take logarithms first for the other case), one season, and several knobs. The true season here was fixed: any variation STL finds is noise.

## Exercises

1. Why does a small $n_s$ give a smaller remainder, and why is that no proof of a better split?
2. What is the period of the energy data for its yearly wave?

### Solutions

1. It has more freedom to absorb noise into the season. A smaller training remainder proves nothing (2.6).
2. 365.25 days.

## Summary

- Smooth each position of the cycle on its own.
- The seasonal span says how fast the season may change.
