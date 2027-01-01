# 4.2 Simple exponential smoothing

**Question.** Must we keep the whole past to average it?

**You need:** 4.1. **You get:** the recursion, which needs one number of memory.

## The idea

No. The weighted sum of 4.1 can be updated one step at a time. Keep one number, the **level**:

$$\ell_t = \alpha y_t + (1-\alpha)\,\ell_{t-1} = \ell_{t-1} + \alpha\,(y_t - \ell_{t-1}) \tag{1}$$
$$\hat y_{T+h} = \ell_T \tag{2}$$

Read the second form of (1): the new level is the old one, corrected by a fraction $\alpha$ of the **surprise**. Unrolling the recursion gives back the geometric weights.

The forecast (2) is **flat** for every horizon: this method knows about a level, nothing else. The start $\ell_0$ is a choice; here $\ell_0 = y_1$, and its influence fades like $(1-\alpha)^t$.

## The picture

A **simulated** level that drifts, seen through noise. The grey dashes are the true level.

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

y, truth, t = column('level.csv', 1), column('level.csv', 2), np.arange(300)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, 'o', color=GRAY, markersize=3, label='observed'); plt.plot(t, truth, '--', color='#000000', label='true level')
plt.plot(t, ses(y, 0.05)[0], color=BLUE, linewidth=2, label='alpha 0.05'); plt.plot(t, ses(y, 0.8)[0], color=ORANGE, label='alpha 0.8')
plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for a in (0.05, 0.3, 0.8):
    fitted, level = ses(y, a)
    print(f'alpha {a}: level {level:.3f}, one-step RMSE {np.sqrt(np.mean((y[1:] - fitted[1:]) ** 2)):.3f}, forecasts ' + ' '.join(f'{level:.2f}' for _ in range(3)))
```

```text
alpha 0.05: level 57.657, one-step RMSE 4.104, forecasts 57.66 57.66 57.66
alpha 0.3: level 59.975, one-step RMSE 3.603, forecasts 59.98 59.98 59.98
alpha 0.8: level 61.394, one-step RMSE 4.008, forecasts 61.39 61.39 61.39
```

## Check

The recursion must equal the explicit weighted sum, start included.

```python
n, a = len(y), 0.3
total = (1 - a) ** (n - 1) * y[0] + sum(a * (1 - a) ** j * y[n - 1 - j] for j in range(n - 1))
check(abs(total - ses(y, a)[1]) < 1e-9, 'same level')
print(f'level as a sum: {total:.3f}')
```

```text
level as a sum: 59.975
```

### Answer

No: one number, the level, is enough. With $\alpha=0.3$ it is 59.975, the same from the recursion, from the explicit sum and in `Decimal64`. The one-step RMSE is 3.60, better than with 0.05 (4.10) or 0.8 (4.01).

## Limits

A flat forecast lags behind a trend for ever. And $\alpha$ was picked by hand here.

## Exercises

1. What happens with $\alpha\to0$?
2. A value is wildly wrong. How long does it affect the level?

### Solutions

1. The level never moves from its start.
2. For ever in principle, but its weight shrinks by $1-\alpha$ each step.

## Summary

- One number of memory, corrected by part of each surprise.
- The forecast is flat.
