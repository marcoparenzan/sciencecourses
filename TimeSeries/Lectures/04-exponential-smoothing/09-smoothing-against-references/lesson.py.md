# 4.9 Smoothing against the reference forecasts

**Question.** Does smoothing earn its place?

**You need:** 4.8, 2.7. **You get:** an honest contest.

## The idea

Part 2 set the rule: a method stays only if it beats a simpler one **on the same unseen data**. Now the contest.

For a series with a season, the simple opponent is the seasonal naive; without one, the naive forecast and the mean. The method's parameters are estimated at each origin from its past only, or fixed beforehand.

A scaled view helps: report each error divided by that of the reference. Below 1, the method adds something.

## The picture

Rolling origin on the **simulated** daily energy: 14 days ahead, 26 origins.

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

def ses(y, alpha):
    level, fitted = y[0], np.array(y, dtype=float)
    for t in range(1, len(y)):
        fitted[t] = level
        level = level + alpha * (y[t] - level)
    return fitted, level

def holt(y, alpha, beta, phi=1.0):
    level, slope = y[0], y[1] - y[0]
    fitted = np.array(y, dtype=float)
    for t in range(1, len(y)):
        fitted[t] = level + phi * slope
        previous = level
        level = fitted[t] + alpha * (y[t] - fitted[t])
        slope = beta * (level - previous) + (1 - beta) * phi * slope
    return fitted, level, slope

def holt_path(level, slope, h, phi=1.0):
    return level + slope * np.cumsum(phi ** np.arange(1, h + 1))

def holt_winters(y, m, alpha, beta, gamma, h, multiplicative=False):
    first = y[:m].mean()
    slope = (y[m:2 * m].mean() - first) / m
    level = first + slope * (m - 1) / 2
    base = first + slope * (np.arange(m) - (m - 1) / 2)
    season = y[:m] / base if multiplicative else y[:m] - base
    fitted = np.array(y, dtype=float)
    for t in range(m, len(y)):
        s, expected = season[t % m], level + slope
        fitted[t] = expected * s if multiplicative else expected + s
        previous = level
        level = alpha * (y[t] / s if multiplicative else y[t] - s) + (1 - alpha) * expected
        slope = beta * (level - previous) + (1 - beta) * slope
        season[t % m] = gamma * (y[t] / expected if multiplicative else y[t] - expected) + (1 - gamma) * s
    steps = np.arange(1, h + 1)
    pattern = season[(len(y) + steps - 1) % m]
    forecast = (level + steps * slope) * pattern if multiplicative else level + steps * slope + pattern
    return fitted, forecast

y = column('energy.csv', 1)

def damped_winters(past, h, m=7, alpha=0.2, beta=0.01, gamma=0.15, phi=0.98):
    first = past[:m].mean()
    slope = (past[m:2 * m].mean() - first) / m
    level = first + slope * (m - 1) / 2
    season = past[:m] - (first + slope * (np.arange(m) - (m - 1) / 2))
    for t in range(m, len(past)):
        s, damped = season[t % m], level + phi * slope
        previous = level
        level = alpha * (past[t] - s) + (1 - alpha) * damped
        slope = beta * (level - previous) + (1 - beta) * phi * slope
        season[t % m] = gamma * (past[t] - damped) + (1 - gamma) * s
    steps = np.arange(1, h + 1)
    return level + slope * np.cumsum(phi ** steps) + season[(len(past) + steps - 1) % m]

origins = np.arange(364, len(y) - 13, 14)
naive = np.array([np.mean(np.abs(y[T:T + 14] - y[T - 7:T][np.arange(14) % 7])) for T in origins])
smooth = np.array([np.mean(np.abs(y[T:T + 14] - damped_winters(y[:T], 14))) for T in origins])
plt.figure(figsize=(9, 4.2)); plt.plot(origins, naive, 'o-', color=ORANGE, markersize=4, label='seasonal naive'); plt.plot(origins, smooth, 'o-', color=BLUE, markersize=4, label='Holt-Winters, damped')
plt.xlabel('origin'); plt.ylabel('MAE, kWh'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print(f'energy: Holt-Winters {smooth.mean():.1f}, seasonal naive {naive.mean():.1f}, ratio {smooth.mean() / naive.mean():.2f}, wins {np.sum(smooth < naive)} of {len(naive)}')
z = column('level.csv', 1)
r = (5 ** 0.5 - 1) / 2

def fitted_alpha(v):
    lo, hi = 0.0, 1.0
    f = lambda a: np.sum((v - ses(v, a)[0]) ** 2)
    while hi - lo > 1e-4:
        a, b = hi - r * (hi - lo), lo + r * (hi - lo)
        if f(a) < f(b):
            hi = b
        else:
            lo = a
    return (lo + hi) / 2

smoothing = np.mean([abs(z[T] - ses(z[:T], fitted_alpha(z[:T]))[1]) for T in range(100, 300)])
print(f'level: simple smoothing {smoothing:.3f}, naive {np.mean(np.abs(z[100:] - z[99:-1])):.3f}, mean {np.mean([abs(z[T] - z[:T].mean()) for T in range(100, 300)]):.3f}')
```

```text
energy: Holt-Winters 16.4, seasonal naive 18.7, ratio 0.88, wins 22 of 26
level: simple smoothing 3.122, naive 3.739, mean 4.751
```

## Check

The ratio must be below 1 for the method to be kept.

```python
check(smooth.mean() < naive.mean(), 'Holt-Winters earns its place here')
print('checked')
```

```text
checked
```

### Answer

Here it does. On the energy data damped Holt-Winters has a MAE of 16.4 against 18.7 for the seasonal naive, ratio 0.88, winning 22 origins of 26. On the level series smoothing beats both the naive forecast and the mean: 3.12 against 3.74 and 4.75.

## Limits

Two series, both simulated and friendly to these methods. On a real series the ratio can be above 1, and then the reference is the answer.

## Exercises

1. Why estimate the parameters again at each origin?
2. Holt-Winters ignores the yearly wave of the energy data. Why does it still win?

### Solutions

1. Otherwise the parameters would have seen the values being forecast.
2. It averages many weeks instead of copying one, and its level follows the slow yearly movement.

## Summary

- Always run the reference on the same origins.
- Keep the method only if the ratio is clearly below 1.
