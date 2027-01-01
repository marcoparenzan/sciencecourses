# 5.1 Moving averages

**Question.** How long should the window be to see the trend and nothing else?

**You need:** 1.3. **You get:** the simplest trend estimate and what it does to a season.

## The idea

A **centred** moving average replaces each value with the mean of its neighbours:

$$\hat T_t = \frac1m\sum_{j=-k}^{k} y_{t+j}, \qquad m = 2k+1 \tag{1}$$

If the season has period $m$ and sums to zero over a cycle, a window of exactly $m$ values **cancels** it completely, whatever its shape. That is why the window length should equal the period.

When $m$ is even there is no central point: average two adjacent windows, which gives weight $1/(2m)$ to the two ends and $1/m$ to the rest (a **$2\times m$** average).

The price: no value for the first and last $k$ instants, and because it reads the future it describes the past only (1.2: not causal).

## The picture

The **simulated** monthly series with an additive season, smoothed with three windows.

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

y, t = column('season.csv', 1), np.arange(144)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, color=GRAY, linewidth=0.8, label='data')
for m, color in ((5, GREEN), (12, BLUE), (25, ORANGE)):
    plt.plot(t, centred(y, m), color=color, linewidth=2, label=f'window {m}')
plt.legend(loc='upper left'); plt.xlabel('month')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

How rough is each estimate? The trend was built as $200 + 0.6t$.

```python
line = 200 + 0.6 * t
for m in (5, 11, 12, 13, 25):
    d = centred(y, m) - line
    print(f'window {m:2}: RMS distance from the true trend {np.sqrt(np.nanmean(d ** 2)):.2f}, defined at {np.sum(~np.isnan(d))} months')
```

```text
window  5: RMS distance from the true trend 11.37, defined at 140 months
window 11: RMS distance from the true trend 1.66, defined at 134 months
window 12: RMS distance from the true trend 0.80, defined at 132 months
window 13: RMS distance from the true trend 1.43, defined at 132 months
window 25: RMS distance from the true trend 0.85, defined at 120 months
```

## Check

A pure season of period 12 must average to zero.

```python
i = np.arange(60)
pure = np.sin(2 * np.pi * i / 12) + 0.5 * np.cos(4 * np.pi * i / 12)
left = np.nanmax(np.abs(centred(pure, 12)))
print(f'largest value left: {left:.1e}')
check(left < 1e-12, 'the season cancels')
```

```text
largest value left: 6.3e-16
```

### Answer

One period, 12 here. The distance from the true trend is 11.37 with a window of 5, 0.80 with 12, and about twice that with 11 or 13: only a whole cycle cancels the season.

## Limits

No values at the ends, exactly where a forecast needs them; one outlier moves $m$ neighbouring points.

## Exercises

1. Why is window 25 not much worse than 12 here?
2. What does a window of 12 do to a season of period 6?

### Solutions

1. 25 is close to two cycles plus one point: the season nearly cancels, and more points average out more noise, at the price of 24 missing months.
2. It cancels it too: 12 holds two whole cycles of 6.

## Summary

- A window of one period removes the season.
- Centred averages describe, they do not forecast.
