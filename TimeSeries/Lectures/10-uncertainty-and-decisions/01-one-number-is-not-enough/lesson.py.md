# 10.1 Why one number is not enough

**Question.** "Tomorrow: 512 kWh." How wrong can that be?

**You need:** 2.1, 2.7. **You get:** a forecast as a range of outcomes.

## The idea

A point forecast is the centre of a distribution that has been thrown away. Two forecasts of 512 can mean "between 505 and 519" or "between 400 and 620", and they call for different actions.

Three ways to keep the information:

- a **prediction interval**: a range that contains the outcome with a stated probability;
- **quantiles**: the value exceeded with probability 10 %, 1 %;
- a full **distribution** or a set of simulated futures.

The simplest source is the past: look at the errors the method made before, in a rolling origin (2.7), and assume the future ones are like them.

## The picture

Seasonal naive forecasts of the daily energy, and the errors from many origins.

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
errors = seasonal_errors(y, 7, 1, 365)[:, 0]
plt.figure(figsize=(9, 4.2)); plt.plot(np.arange(len(errors)), errors, color=BLUE, linewidth=0.8); plt.xlabel('origin'); plt.ylabel('error, kWh')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The quantiles of the errors give a range around the next forecast.

```python
point = y[-7]
low, high = point + np.quantile(errors, 0.1), point + np.quantile(errors, 0.9)
print(f'forecast {point:.1f}, 80 % range {low:.1f} to {high:.1f}')
```

```text
forecast 691.7, 80 % range 663.2 to 722.9
```

## Check

Build the range from the first half of the errors, count how often the second half falls inside.

```python
half = len(errors) // 2
a, b = np.quantile(errors[:half], 0.1), np.quantile(errors[:half], 0.9)
inside = np.mean((errors[half:] >= a) & (errors[half:] <= b))
print(f'{100 * inside:.0f} % of the later errors inside the 80 % range')
check(abs(inside - 0.8) < 0.12, 'close to 80 %')
```

```text
69 % of the later errors inside the 80 % range
```

### Answer

The number alone does not say. From the past errors, 80 % of the time the next value should be between 663 and 723 around a forecast of 692. Tested honestly, a range built on the first half of the errors caught only **69 %** of the later ones: the errors changed over the year, and a first interval is a first interval.

## Limits

Past errors describe the future only if the world behaves the same. An interval never contains the surprises that have never happened.

## Exercises

1. What does an 80 % interval promise?
2. Why are the errors of the fitted values too optimistic?

### Solutions

1. That in the long run 80 % of the outcomes fall inside such intervals.
2. The model was fitted to those values.

## Summary

- A forecast is a distribution.
- Past errors give a first interval.
