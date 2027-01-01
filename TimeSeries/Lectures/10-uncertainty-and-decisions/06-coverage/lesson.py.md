# 10.6 Coverage: are the intervals honest?

**Question.** The model says 95 %. Is it 95 %?

**You need:** 10.3, 2.7. **You get:** how to test intervals.

## The idea

**Coverage** is the share of outcomes that fell inside the interval:

$$\hat c = \frac1n\sum_{t} \mathbf 1\{L_t \le y_t \le U_t\} \tag{1}$$

Compare it with the **nominal** level, on forecasts made in advance, horizon by horizon. With $n$ independent cases, $\hat c$ itself varies by about $\pm 2\sqrt{c(1-c)/n}$.

Coverage alone is not enough: an enormous interval covers everything. Between intervals of honest coverage, prefer the **narrower** (sharpness). And look at whether misses cluster in time.

## The picture

Seasonal naive forecasts 14 days ahead with intervals $\hat y\pm1.96\,s\sqrt{k}$, where $s$ comes from the first year and $k$ is the number of weeks ahead.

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

def seasonal_naive(train, m, horizon):
    return np.array([train[len(train) - m + h % m] for h in range(horizon)])

def seasonal_errors(y, m, horizon, start):
    """Errors of the seasonal naive forecast from rolling origins: one row per origin, one column per horizon."""
    return np.array([y[t:t + horizon] - seasonal_naive(y[:t], m, horizon) for t in range(start, len(y) - horizon + 1)])

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def fit_ar1(y):
    X = np.array([np.ones(len(y) - 1), y[:-1]]).T
    c, phi = ols(X, y[1:])
    return c, phi, y[1:] - X @ np.array([c, phi])

def pinball(actual, q, p):
    e = actual - q
    return np.mean(np.maximum(p * e, (p - 1) * e))

y = column('energy.csv', 1)
s = np.sqrt(np.mean((y[7:365] - y[:358]) ** 2))
rows = seasonal_errors(y, 7, 14, 365)[::7]
horizon = np.arange(1, 15)
steps = np.sqrt((horizon - 1) // 7 + 1)

def cover(z, grow):
    half = z * s * (steps if grow else np.ones(14))
    return np.mean(np.abs(rows) <= half, axis=0)

plt.figure(figsize=(9, 4.2)); plt.plot(horizon, cover(1.96, False), 'o-', color=ORANGE, label='same width'); plt.plot(horizon, cover(1.96, True), 'o-', color=BLUE, label='growing width')
plt.plot(horizon, np.full(14, 0.95), '--', color=GRAY, label='nominal'); plt.legend(loc='lower left'); plt.xlabel('days ahead'); plt.ylim(0.5, 1.02)
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for level, z in ((0.8, 1.2816), (0.95, 1.96)):
    a, b = cover(z, False), cover(z, True)
    print(f'nominal {100 * level:.0f} %: week 1 {100 * a[:7].mean():.0f} %; week 2 same width {100 * a[7:].mean():.0f} %, growing {100 * b[7:].mean():.0f} %')
print(f'{len(rows)} origins; uncertainty of one coverage near 95 %: ±{200 * np.sqrt(0.95 * 0.05 / len(rows)):.0f} %')
```

```text
nominal 80 %: week 1 73 %; week 2 same width 71 %, growing 85 %
nominal 95 %: week 1 92 %; week 2 same width 89 %, growing 97 %
50 origins; uncertainty of one coverage near 95 %: ±6 %
```

## Check

The library function, on the first day ahead.

```python
c = cover(1.96, False)[0]
print(f'{100 * c:.1f} %')
check(0 <= c <= 1, 'a share')
```

```text
90.0 %
```

### Answer

Not quite. In the first week the 95 % intervals cover 92 % and the 80 % ones 73 %. In the second week a constant width covers 89 % while the growing one covers 97 %: too cautious instead of too bold. With 50 origins, each figure near 95 % is uncertain by about 6 points.

## Limits

Forecasts from overlapping origins are not independent, so the real uncertainty of the coverage is larger than the formula says.

## Exercises

1. Coverage 99 % for a nominal 80 %: is it good?
2. What does a run of consecutive misses suggest?

### Solutions

1. No: the intervals are far wider than needed.
2. The spread changes in time, or the forecast has drifted.

## Summary

- Count the outcomes inside, out of sample.
- Honest first, then narrow.
