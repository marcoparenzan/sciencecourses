# 10.2 Intervals from normal errors

**Question.** Can an interval come from one number, the standard deviation of the errors?

**You need:** 10.1, 7.7. **You get:** forecast plus or minus z sigma.

## The idea

If the errors are normal with mean zero and standard deviation $\sigma$, then

$$\hat y \pm z\,\sigma \quad\text{contains the outcome with probability}\quad P(|Z|\le z) \tag{1}$$

| Level | 50 % | 80 % | 90 % | 95 % | 99 % |
|---|---|---|---|---|---|
| $z$ | 0.67 | 1.28 | 1.64 | 1.96 | 2.58 |

Three assumptions hide inside: errors **centred** on zero, of **constant** spread, and **normal**. Check them on the errors before trusting the interval (7.7).

## The picture

Histogram of the one-step errors of the seasonal naive forecast, with the normal density of the same spread.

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
errors = y[365:] - y[358:-7]
sd = np.sqrt(np.mean(errors ** 2))
centres = -60 + np.arange(21) * 6
share = np.array([np.sum((errors >= c - 3) & (errors < c + 3)) / (len(errors) * 6.0) for c in centres])
plt.figure(figsize=(9, 4.2)); plt.bar(centres, share, color=BLUE, width=5); plt.plot(centres, np.exp(-centres ** 2 / (2 * sd * sd)) / (sd * np.sqrt(2 * np.pi)), color=ORANGE, linewidth=2); plt.xlabel('error, kWh')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for level, z in (('0.8', 1.2816), ('0.95', 1.96)):
    print(f'{level}: z = {z:.3f}, half width {z * sd:.1f} kWh')
```

```text
0.8: z = 1.282, half width 28.9 kWh
0.95: z = 1.960, half width 44.3 kWh
```

## Check

Does the share inside match the level?

```python
for level, z in ((0.5, 0.6745), (0.8, 1.2816), (0.95, 1.96)):
    inside = np.mean(np.abs(errors) <= z * sd)
    print(f'level {100 * level:.0f} %: inside {100 * inside:.0f} %')
    check(abs(inside - level) < 0.07, 'close to the level')
```

```text
level 50 %: inside 49 %
level 80 %: inside 79 %
level 95 %: inside 96 %
```

### Answer

Yes, when the assumptions hold. With half widths of 28.9 kWh (80 %) and 44.3 kWh (95 %) the shares inside are 79 % and 96 %, and 49 % for the 50 % interval. The computation gives the same numbers in `double` and `Decimal64`.

## Limits

The spread here was measured on the same errors that are counted. With a skewed or heavy tailed error distribution the far levels are the ones that fail.

## Exercises

1. Which $z$ for a 99 % interval?
2. What if the errors have a mean of 5?

### Solutions

1. 2.58.
2. The intervals are off centre: correct the bias first.

## Summary

- Forecast ± z σ.
- Check centre, spread and shape.
