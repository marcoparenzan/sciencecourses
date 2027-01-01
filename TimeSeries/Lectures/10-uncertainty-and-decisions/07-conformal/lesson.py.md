# 10.7 Conformal intervals

**Question.** The model is a black box with no formula for its uncertainty. What then?

**You need:** 10.6. **You get:** an interval from a calibration set, for any model.

## The idea

**Split conformal prediction** (Vovk and co-authors). Keep a **calibration set** that the model has not seen, collect the absolute errors there, and take the

$$\lceil (n+1)\,c \rceil\text{-th smallest of the } n \text{ errors} \tag{1}$$

as the half width: $\hat y \pm q$. If the errors are **exchangeable** (their order does not matter), coverage is at least $c$, for any model and any distribution.

A time series is not exchangeable: its errors drift and cluster. The method is still useful, computed on a **sliding** window of recent errors, but the guarantee is gone and coverage must be checked (10.6).

## The picture

Seasonal naive, one day ahead: half width from the last 100 errors, recomputed every day.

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
errors = y[7:] - y[:-7]

def conformal(window, level):
    ordered = np.sort(np.abs(window))
    rank = int(np.ceil((len(ordered) + 1) * level - 1e-9))
    return np.inf if rank > len(ordered) else ordered[rank - 1]

width = np.array([conformal(errors[i - 100:i], 0.9) for i in range(100, len(errors))])
plt.figure(figsize=(9, 4.2)); plt.plot(np.arange(len(width)), np.abs(errors[100:]), color=GRAY, linewidth=0.6, label='|error|'); plt.plot(np.arange(len(width)), width, color=BLUE, linewidth=2, label='90 % half width'); plt.legend(loc='upper left'); plt.xlabel('day')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for level in (0.8, 0.9):
    inside = np.mean(np.array([abs(errors[i]) <= conformal(errors[i - 100:i], level) for i in range(100, len(errors))]))
    print(f'nominal {100 * level:.0f} %: covered {100 * inside:.1f} %')
print(f'with only 8 calibration errors, the 90 % half width is {conformal(errors[:8], 0.9)}')
```

```text
nominal 80 %: covered 78.7 %
nominal 90 %: covered 89.0 %
with only 8 calibration errors, the 90 % half width is inf
```

## Check

On exchangeable errors the guarantee holds: pure noise, many trials.

```python
rng = np.random.default_rng(8)
data = rng.normal(size=(5000, 51))
hits = np.mean(np.array([abs(row[50]) <= conformal(row[:50], 0.9) for row in data]))
print(f'coverage on noise {100 * hits:.1f} %')
check(abs(hits - 0.9) < 0.02, 'guarantee')
```

```text
coverage on noise 90.1 %
```

### Answer

Use its recent errors. The sliding conformal width covers 78.7 % for a nominal 80 % and 89.0 % for 90 %. On pure noise the guarantee shows (about 90 %). With 8 calibration errors a 90 % statement is impossible, and the function honestly returns infinity.

## Limits

The interval is symmetric and has the same width for easy and hard days, unless the errors are scaled by a model of the spread (8.3). The guarantee is on average, not for each particular day.

## Exercises

1. How many calibration errors are needed at least for 95 %?
2. Why must the calibration set not be used in fitting?

### Solutions

1. 19, since $\lceil 20\cdot0.95\rceil=19$.
2. Its errors there would be smaller than on new data.

## Summary

- Rank of past errors gives the width.
- Guaranteed for exchangeable errors, to be checked on series.
