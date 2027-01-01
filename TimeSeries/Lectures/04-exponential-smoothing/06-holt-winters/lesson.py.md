# 4.6 Holt-Winters: adding a season

**Question.** How is a season smoothed while the level and the slope move under it?

**You need:** 4.4, 1.3. **You get:** level, slope and season together.

## The idea

Winters (1960) adds $m$ seasonal states, one per position in the cycle:

$$\ell_t = \alpha\,(y_t - s_{t-m}) + (1-\alpha)(\ell_{t-1}+b_{t-1}) \tag{1}$$
$$b_t = \beta\,(\ell_t-\ell_{t-1}) + (1-\beta)\, b_{t-1} \tag{2}$$
$$s_t = \gamma\,(y_t - \ell_{t-1}-b_{t-1}) + (1-\gamma)\, s_{t-m} \tag{3}$$

The level is smoothed from the **deseasonalised** value, the season from the **detrended** one. The forecast is

$$\hat y_{T+h} = \ell_T + h\, b_T + s_{T+h-m\lceil h/m\rceil} \tag{4}$$

The start needs two full cycles: the slope from the difference of their means, the season from what the first cycle leaves over.

## The picture

**Simulated** monthly values: trend plus an additive season. The last two years are forecast.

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

y, t = column('season.csv', 1), np.arange(144)
fitted, forecast = holt_winters(y[:120], 12, 0.3, 0.05, 0.2, 24)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, color=GRAY, label='data'); plt.plot(t[12:120], fitted[12:], color=BLUE, label='one step ahead')
plt.plot(t[120:], forecast, color=ORANGE, linewidth=2, label='forecast'); plt.legend(loc='upper left'); plt.xlabel('month')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
hw = np.mean(np.abs(y[120:] - forecast))
naive = np.mean(np.abs(y[120:] - y[108:120][np.arange(24) % 12]))
_, check_forecast = holt_winters(y[:120], 12, 0.3, 0.05, 0.2, 24)
print(f'MAE over 24 months: Holt-Winters {hw:.2f}, seasonal naive {naive:.2f}')
```

```text
MAE over 24 months: Holt-Winters 2.55, seasonal naive 11.58
```

## Check

A line plus a season that sums to zero must be reproduced exactly.

```python
shape = np.array([-3.0, 1.0, 4.0, -2.0])
exact = 10 + 0.5 * np.arange(40) + shape[np.arange(40) % 4]
fitted, forecast = holt_winters(exact, 4, 0.5, 0.3, 0.4, 4)
check(np.sum((exact - fitted) ** 2) < 1e-18, 'no error on an exact series')
print('next four: ' + ' '.join(f'{v:.1f}' for v in forecast))
```

```text
next four: 27.0 31.5 35.0 29.5
```

### Answer

With a third set of states, one per month. Over 24 months the MAE is 2.55 against 11.58 for the seasonal naive, because the latter ignores the trend and copies the noise of one year.

## Limits

One season only, of fixed length, with a constant amplitude in units. The parameters here were chosen by hand (4.8 estimates them).

## Exercises

1. How many numbers of memory does the method keep for monthly data?
2. What does $\gamma=0$ mean?

### Solutions

1. Level, slope and 12 seasonal values: 14.
2. The season never changes from its first estimate.

## Summary

- Three recursions: level, slope, season.
- Needs two full cycles to start.
