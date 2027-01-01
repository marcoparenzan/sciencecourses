# 5.2 Classical decomposition

**Question.** How is a season estimated once the trend is known?

**You need:** 5.1. **You get:** trend, season and remainder in four steps.

## The idea

The classical recipe, for an additive series:

1. trend $\hat T_t$: centred average with window $m$;
2. detrended values $d_t = y_t - \hat T_t$;
3. season: the mean of $d_t$ for each position in the cycle, then shifted so that the $m$ values sum to zero:
$$\hat S_j = \bar d_j - \frac1m\sum_{i}\bar d_i \tag{1}$$
4. remainder $\hat R_t = y_t - \hat T_t - \hat S_{t \bmod m}$.

Step 3 assumes that the season is **the same every year**. The shift in (1) makes the split unique: without it a constant could move freely between trend and season.

## The picture

The three parts of the **simulated** monthly series.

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

def classical(v, m):
    trend = centred(v, m)
    d = v - trend
    phase = np.array([np.nanmean(d[j::m]) for j in range(m)])
    season = (phase - phase.mean())[np.arange(len(v)) % m]
    return trend, season, v - trend - season

y, t = column('season.csv', 1), np.arange(144)
trend, season, rest = classical(y, 12)
panels(t, (('trend', trend, BLUE), ('season', season, GREEN), ('remainder', rest, ORANGE)))
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The estimated season against the one used to build the series.

```python
built = np.array([-20, -16, -6, 2, 10, 18, 24, 20, 8, -6, -14, -20])
print('month  built  estimated')
for j in range(12):
    print(f'{j + 1:5} {built[j]:6} {season[j]:10.1f}')
print(f'remainder standard deviation: {np.sqrt(np.nanmean(rest ** 2)):.2f} (noise used: 3)')
```

```text
month  built  estimated
    1    -20      -20.0
    2    -16      -17.0
    3     -6       -5.3
    4      2        2.2
    5     10       10.8
    6     18       16.7
    7     24       24.4
    8     20       20.6
    9      8        8.8
   10     -6       -8.2
   11    -14      -12.5
   12    -20      -20.5
remainder standard deviation: 2.73 (noise used: 3)
```

## Check

The seasonal values sum to zero, and the parts add back.

```python
check(abs(season[:12].sum()) < 1e-9, 'sums to zero')
check(np.nanmax(np.abs(trend + season + rest - y)) < 1e-9, 'adds back')
print('checked')
```

```text
checked
```

### Answer

By averaging the detrended values month by month. The estimates are within 2.2 units of the values used to build the series, and the remainder has a standard deviation of 2.73 where the noise had 3.

## Limits

A fixed season, missing ends, no resistance to outliers. STL (5.4) addresses the first and the third.

## Exercises

1. How would you adapt the recipe to a multiplicative series?
2. Why does the trend leak noise?

### Solutions

1. Divide instead of subtract, and make the season average 1; or take logarithms first.
2. It is an average of 12 noisy values: less noisy, not noise free.

## Summary

- Average out the season, average the detrended values by position.
- Classical decomposition assumes a season that never changes.
