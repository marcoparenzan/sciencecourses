# 5.3 Local regression: LOESS

**Question.** Can a trend be estimated at the last point too, and bend freely?

**You need:** 5.1. **You get:** a smoother that reaches the ends.

## The idea

**LOESS** fits, around each target time $x$, a straight line to the nearest $q$ points, with weights that fall to zero at the edge of the neighbourhood:

$$w_i = \left(1 - \left|\frac{x_i - x}{h}\right|^3\right)^3 \tag{1}$$

$h$ being the distance to the farthest of the $q$ points. The value of that line at $x$ is the estimate.

Compared with a moving average: it reproduces straight lines exactly, also at the ends, where the neighbourhood is one-sided; and it can be evaluated between or beyond the observations.

The span $q$ is the only knob: small follows the noise, large irons out real bends.

## The picture

Three spans on the **simulated** bending series.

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

y, t = column('curve.csv', 1), np.arange(60)

def smooth(v, span):
    return np.array([loess(v, span, i) for i in range(len(v))])

plt.figure(figsize=(9, 4.5)); plt.plot(t, y, 'o', color=GRAY, markersize=4, label='data')
for q, color in ((7, ORANGE), (21, BLUE), (59, GREEN)):
    plt.plot(t, smooth(y, q), color=color, linewidth=2, label=f'span {q}')
plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Distance from the curve used to build the data, $20+0.9t-0.006t^2$.

```python
curve = 20 + 0.9 * t - 0.006 * t * t
for q in (5, 7, 13, 21, 35, 59):
    s = smooth(y, q)
    print(f'span {q:2}: RMS error {np.sqrt(np.mean((s - curve) ** 2)):.2f}, value at the last point {s[-1]:.2f}')
```

```text
span  5: RMS error 1.89, value at the last point 47.41
span  7: RMS error 1.50, value at the last point 48.38
span 13: RMS error 0.99, value at the last point 49.72
span 21: RMS error 0.70, value at the last point 51.08
span 35: RMS error 0.40, value at the last point 51.95
span 59: RMS error 0.72, value at the last point 53.09
```

## Check

A straight line must be reproduced everywhere, ends included.

```python
line = 5 - 0.5 * np.arange(40)
gap = np.max(np.abs(smooth(line, 11) - line))
print(f'largest gap {gap:.1e}')
check(gap < 1e-9, 'lines are exact')
```

```text
largest gap 3.6e-15
```

### Answer

Yes. LOESS reaches the last point and follows the bend. The RMS error from the true curve is smallest at span 35 (0.40): 5 follows noise (1.89), 59 is too stiff (0.72).

## Limits

At the ends the estimate leans on one side and is more uncertain. Extrapolating the local line far beyond the data is not a forecast method.

## Exercises

1. What does a span larger than the series do?
2. Why weights that fall smoothly to zero?

### Solutions

1. $h$ keeps growing, the weights become equal, and the result tends to one straight line.
2. So that a point entering or leaving the neighbourhood does not make the curve jump.

## Summary

- A weighted line around each point.
- The span trades noise against bias.
