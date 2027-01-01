# 5.5 Robust STL and outliers

**Question.** Do three wild months spoil the trend and the season of all the others?

**You need:** 5.4, 1.6. **You get:** a decomposition that outliers do not bend.

## The idea

LOESS minimises squares, so a single wild value pulls the line towards itself, and STL spreads it into the trend and into the same month of other years.

The **robust** version repeats the decomposition, giving each point a weight that falls as its remainder grows:

$$\rho_t = B\!\left(\frac{|R_t|}{6\,\mathrm{median}|R|}\right), \qquad B(u) = (1-u^2)^2 \text{ for } u<1, \text{ else } 0 \tag{1}$$

A point six "typical remainders" away gets weight zero. The outlier then stays where it belongs: in the remainder, clearly visible.

## The picture

The monthly series with three months disturbed (40, 41 and 95).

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

y, t = column('spiked.csv', 1), np.arange(144)
plain = stl(y, 12, 13)
robust = stl(y, 12, 13, robust=5)
panels(t, (('data', y, GRAY), ('trend: plain', plain[0], ORANGE), ('trend: robust', robust[0], BLUE), ('remainder: robust', robust[2], BLUE)))
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, parts in (('robust=0', plain), ('robust=5', robust)):
    r = parts[2]
    others = r[[i for i in range(len(r)) if i not in (40, 41, 95)]]
    print(f'{name}: remainder at 40, 41, 95 = {r[40]:.1f}, {r[41]:.1f}, {r[95]:.1f}; elsewhere RMS {np.sqrt(np.mean(others ** 2)):.2f}')
```

```text
robust=0: remainder at 40, 41, 95 = 48.1, 29.2, -45.3; elsewhere RMS 4.15
robust=5: remainder at 40, 41, 95 = 65.6, 43.4, -57.2; elsewhere RMS 2.53
```

## Check

The values added were +60, +45 and −55: the robust remainder must recover them within the noise.

```python
check(abs(robust[2][40] - 60) < 10 and abs(robust[2][41] - 45) < 10 and abs(robust[2][95] + 55) < 10, 'the outliers are in the remainder')
print('checked')
```

```text
checked
```

### Answer

Plain STL lets them. The three disturbances (+60, +45, −55) appear in the remainder as only 48.1, 29.2 and −45.3, the rest having leaked into trend and season; elsewhere the remainder has RMS 4.15. The robust version recovers 65.6, 43.4 and −57.2 and the others fall to 2.53.

## Limits

A genuine lasting change would be down-weighted as if it were an error. And the method reads the whole series: it finds outliers in the past, it does not raise live alarms.

## Exercises

1. Why the median of $|R|$ and not the standard deviation?
2. Which weight gets a point whose remainder is 3 medians?

### Solutions

1. The standard deviation is itself inflated by the outliers (1.6).
2. $u=0.5$, weight $(1-0.25)^2 = 0.56$.

## Summary

- Down-weight large remainders and repeat.
- Outliers end up where they can be seen.
