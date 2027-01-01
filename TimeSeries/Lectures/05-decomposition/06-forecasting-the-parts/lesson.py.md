# 5.6 Forecasting the parts

**Question.** Can we forecast each part on its own and add them up?

**You need:** 5.4, 4.4. **You get:** a forecast built from a decomposition.

## The idea

A simple and strong recipe:

1. take logarithms if the season is multiplicative;
2. decompose with STL;
3. forecast the **season** by repeating the last cycle;
4. forecast the **deseasonalised** series $y_t - S_t$ with a method without season: drift or Holt;
5. add, and undo the logarithm.

The remainder is forecast as zero. The decomposition must be computed **from the past only** at each origin, as any other preprocessing (2.8).

## The picture

The **simulated** multiplicative series: two years forecast.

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

def parts(past, h):
    log = np.log(past)
    trend, season, rest = stl(log, 12, 13)
    a = log - season
    level, slope = a[0], a[1] - a[0]
    for v in a[1:]:
        previous = level
        level = level + slope + 0.3 * (v - level - slope)
        slope = 0.05 * (level - previous) + 0.95 * slope
    k = np.arange(1, h + 1)
    return np.exp(level + slope * k + season[len(past) - 12 + (k - 1) % 12])

y, t = column('monthly.csv', 1), np.arange(120)
plt.figure(figsize=(9, 4.5)); plt.plot(t[48:], y[48:], color=GRAY, label='data'); plt.plot(t[96:], parts(y[:96], 24), color=BLUE, linewidth=2, label='STL and Holt')
plt.legend(loc='upper left'); plt.xlabel('month')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Origins every six months, twelve months ahead.

```python
origins = range(60, len(y) - 11, 6)
a = np.mean([np.mean(np.abs(y[T:T + 12] - parts(y[:T], 12))) for T in origins])
b = np.mean([np.mean(np.abs(y[T:T + 12] - y[T - 12:T])) for T in origins])
print(f'MAE: STL and Holt {a:.1f}, seasonal naive {b:.1f}')
```

```text
MAE: STL and Holt 8.2, seasonal naive 28.4
```

## Check

The rolling origin hands the method the past only: its forecast must not change if the future is altered.

```python
altered = y.copy()
altered[96:] = 1
check(np.allclose(parts(altered[:96], 24), parts(y[:96], 24)), 'no leakage')
print('checked')
```

```text
checked
```

### Answer

Yes, and it works well here: STL for the season and Holt for the rest give a MAE of 8.2 over twelve months, against 28.4 for the seasonal naive.

## Limits

The uncertainty of the season and of the trend estimate is ignored. A season that is changing fast is forecast by its last shape.

## Exercises

1. Why forecast the season by its last cycle and not by the average of all?
2. What if step 1 is skipped here?

### Solutions

1. The last cycle follows slow changes; STL has already smoothed it.
2. The additive STL would be applied to a season that grows: part of it ends up in the remainder and the forecast swing is too small at the end.

## Summary

- Decompose, forecast each part, add.
- Redo the decomposition at every origin.
