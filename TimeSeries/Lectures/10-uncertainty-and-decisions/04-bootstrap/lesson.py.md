# 10.4 Bootstrap of the residuals

**Question.** The errors are lopsided: large positive surprises, small negative ones. What interval then?

**You need:** 10.3, 7.7. **You get:** intervals without assuming a shape.

## The idea

Let the data supply the distribution. Draw shocks **with replacement** from the residuals of the model, push them through the model to make one possible future, repeat a few thousand times:

$$y^*_{T+h} = f(y^*_{T+h-1},\dots) + e^*_h, \qquad e^*_h \text{ drawn from } \{\hat e_1,\dots,\hat e_n\} \tag{1}$$

The interval at horizon $h$ is between the quantiles of the simulated values. It can be **asymmetric**, and it works for models whose $\sigma_h$ has no formula.

It still assumes the shocks are independent and identically distributed.

## The picture

**Simulated**: an AR(1) whose shocks are exponential, shifted to mean zero.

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

y = column('skewed.csv', 1)
c, phi, e = fit_ar1(y)
centres = -3 + np.arange(24) * 0.5
plt.figure(figsize=(9, 4.2)); plt.bar(centres, np.array([np.sum((e >= m - 0.25) & (e < m + 0.25)) / (len(e) * 0.5) for m in centres]), color=BLUE, width=0.45); plt.xlabel('residual')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

90 % intervals one step ahead and ten steps ahead, by bootstrap and by the normal formula.

```python
rng = np.random.default_rng(1)
paths = np.zeros((5000, 10))
value = np.full(5000, y[-1])
for h in range(10):
    value = c + phi * value + e[rng.integers(0, len(e), 5000)]
    paths[:, h] = value
sigma = e.std()
point, level = [], y[-1]
for h in range(10):
    level = c + phi * level
    point.append(level)
for h in (0, 9):
    se = sigma * np.sqrt(sum(phi ** (2 * j) for j in range(h + 1)))
    print(f'h = {h + 1:2}: forecast {point[h]:.2f}   bootstrap [{np.quantile(paths[:, h], 0.05):.2f}, {np.quantile(paths[:, h], 0.95):.2f}]   normal [{point[h] - 1.645 * se:.2f}, {point[h] + 1.645 * se:.2f}]')
```

```text
h =  1: forecast 10.23   bootstrap [8.76, 13.22]   normal [7.91, 12.55]
h = 10: forecast 10.13   bootstrap [7.81, 13.38]   normal [7.27, 12.99]
```

## Check

Over the series: how often does the next value fall below the lower limit and above the upper one? Each side should be 5 %.

```python
low, high, z = np.quantile(e, 0.05), np.quantile(e, 0.95), 1.645 * e.std()
print(f'residual quantiles: below {100 * np.mean(e < low):.1f} %, above {100 * np.mean(e > high):.1f} %')
print(f'normal formula:     below {100 * np.mean(e < -z):.1f} %, above {100 * np.mean(e > z):.1f} %')
check(np.mean(e < -z) < 0.01, 'the normal lower limit is never reached')
```

```text
residual quantiles: below 5.0 %, above 5.0 %
normal formula:     below 0.0 %, above 8.7 %
```

### Answer

A bootstrap one. One step ahead it gives [8.76, 13.22] around 10.23, longer above than below; the normal formula gives [7.91, 12.55]. On the residuals, the normal lower limit is **never** crossed and the upper one 8.7 % of the time, instead of 5 % on each side.

## Limits

Shocks with clustering (8.1) must not be drawn independently. Parameter uncertainty is ignored. The extreme quantiles cannot exceed what is in the residuals.

## Exercises

1. Why must the residuals be centred?
2. How would you get a 99.9 % limit?

### Solutions

1. Otherwise their mean acts as a drift.
2. You cannot from 800 residuals alone: a model of the tail would be needed.

## Summary

- Resample residuals, simulate futures.
- Asymmetric intervals for free.
