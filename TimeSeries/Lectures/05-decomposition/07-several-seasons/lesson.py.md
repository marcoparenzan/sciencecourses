# 5.7 Several seasons and Fourier terms

**Question.** Hourly data have a day and a week. How are both modelled?

**You need:** 5.4, 2.3. **You get:** two periods at once, and seasons as sines.

## The idea

Two ways.

**Peel them off.** STL with period 24, then STL of the remainder-plus-trend with period 168.

**Describe them with waves.** A periodic pattern of period $m$ is a sum of sines and cosines:

$$S_t = \sum_{k=1}^{K}\left(a_k \sin\frac{2\pi k t}{m} + b_k\cos\frac{2\pi k t}{m}\right) \tag{1}$$

Each pair is a **harmonic**. A smooth pattern needs few of them: far fewer numbers than $m$ seasonal values. The coefficients come from ordinary least squares, and periods that are not whole numbers (365.25) cost nothing.

## The picture

Two weeks of a **simulated** hourly load, with a daily and a weekly shape.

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

y, t = column('hourly.csv', 1), np.arange(1344)
plt.figure(figsize=(9, 4.2)); plt.plot(t[:336], y[:336], color=GRAY); plt.xlabel('hour'); plt.ylabel('load')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Fit on six weeks, forecast two. A constant plus $K_1$ daily and $K_2$ weekly harmonics.

```python
def waves(past, h, daily, weekly):
    def design(index):
        columns = [np.ones(len(index))]
        for m, count in ((24, daily), (168, weekly)):
            for k in range(1, count + 1):
                if m == 168 and k % 7 == 0:
                    continue
                angle = 2 * np.pi * k * (index % m) / m
                columns += [np.sin(angle), np.cos(angle)]
        return np.array(columns).T
    n = len(past)
    beta = np.linalg.lstsq(design(np.arange(n)), past, rcond=None)[0]
    return design(np.arange(n, n + h)) @ beta

for d, w in ((1, 0), (2, 0), (2, 6), (4, 13)):
    print(f'daily {d}, weekly {w:2}: MAE {np.mean(np.abs(y[1008:] - waves(y[:1008], 336, d, w))):.2f}')
print(f'seasonal naive, one week: MAE {np.mean(np.abs(y[1008:] - y[840:1008][np.arange(336) % 168])):.2f}')
plt.figure(figsize=(9, 4.2)); plt.plot(t[1008:1176], y[1008:1176], color=GRAY, label='data'); plt.plot(t[1008:1176], waves(y[:1008], 168, 4, 13), color=BLUE, linewidth=2, label='harmonics')
plt.legend(loc='upper right')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
daily 1, weekly  0: MAE 8.73
daily 2, weekly  0: MAE 8.54
daily 2, weekly  6: MAE 2.26
daily 4, weekly 13: MAE 2.03
seasonal naive, one week: MAE 2.38
```

## Check

The daily shape was built from two harmonics plus a constant: with no weekly shape, they reproduce it exactly.

```python
i = np.arange(240)
day = 100 + 20 * np.sin(2 * np.pi * (i % 24 - 9) / 24) + 6 * np.sin(4 * np.pi * (i % 24) / 24)
gap = np.max(np.abs(waves(day[:192], 48, 2, 0) - day[192:]))
print(f'largest gap {gap:.1e}')
check(gap < 1e-8, 'two harmonics are enough')
```

```text
largest gap 9.9e-14
```

### Answer

Both periods go into the same least squares fit. With one daily harmonic the MAE is 8.73; adding the weekly waves brings it to 2.26, and (4, 13) to 2.03, below the 2.38 of the weekly seasonal naive.

## Limits

The shape is fixed and smooth: sharp steps, such as a machine switched on at eight, need many harmonics. Holidays need their own terms (8.8).

## Exercises

1. Why are harmonics 7, 14, … of the weekly period left out?
2. How many coefficients does (4, 13) use, against 168 seasonal values?

### Solutions

1. Their frequencies are daily ones ($168/7=24$): the columns would be repeated.
2. $1 + 8 + 24 = 33$ (13 weekly harmonics, one of them, the 7th, left out).

## Summary

- Several seasons: peel them, or add waves.
- Harmonics describe smooth patterns with few numbers.
