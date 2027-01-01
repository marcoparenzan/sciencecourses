# 4.4 Holt: a level and a slope

**Question.** How do we follow a series that climbs, and notices when it stops climbing?

**You need:** 4.2. **You get:** smoothing for trends.

## The idea

Holt (1957) keeps two numbers, a level and a **slope**, and smooths both:

$$\hat y_{t|t-1} = \ell_{t-1}+b_{t-1} \tag{1}$$
$$\ell_t = \hat y_{t|t-1} + \alpha\,(y_t - \hat y_{t|t-1}) \tag{2}$$
$$b_t = \beta\,(\ell_t-\ell_{t-1}) + (1-\beta)\, b_{t-1} \tag{3}$$

The forecast is a straight line: $\hat y_{T+h} = \ell_T + h\,b_T$.

$\alpha$ says how fast the level follows the data, $\beta$ how fast the slope follows the level. A small $\beta$ gives a steady slope that turns late; a large one turns early and shakes.

## The picture

A **simulated** series whose slope changes twice, with forecasts of 30 steps from three points.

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

y, t = column('trend.csv', 1), np.arange(200)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, color=GRAY, label='data')
for T in (60, 110, 170):
    _, level, slope = holt(y[:T], 0.3, 0.1)
    plt.plot(t[T:T + 30], holt_path(level, slope, 30), color=BLUE, linewidth=2)
    plt.plot(t[T:T + 30], np.full(30, ses(y[:T], 0.3)[1]), color=ORANGE, linewidth=2)
plt.legend(loc='upper left'); plt.xlabel('t (blue: Holt, orange: simple smoothing)')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
errors = {'Holt': [], 'simple smoothing': []}
for T in range(40, 191, 5):
    _, level, slope = holt(y[:T], 0.3, 0.1)
    errors['Holt'].append(np.mean(np.abs(y[T:T + 10] - holt_path(level, slope, 10))))
    errors['simple smoothing'].append(np.mean(np.abs(y[T:T + 10] - ses(y[:T], 0.3)[1])))
print('MAE over 10 steps: ' + ', '.join(f'{k} {np.mean(v):.2f}' for k, v in errors.items()))
_, level, slope = holt(y, 0.3, 0.1)
print(f'final level {level:.2f}, slope {slope:.3f}')
```

```text
MAE over 10 steps: Holt 2.74, simple smoothing 3.92
final level 173.31, slope 0.550
```

## Check

On an exact straight line Holt must make no error at all.

```python
line = 3.0 + 2 * np.arange(50)
fitted, level, slope = holt(line, 0.4, 0.2)
forecast = holt_path(level, slope, 5)[-1]
check(np.sum((line - fitted) ** 2) < 1e-18 and abs(forecast - 111) < 1e-9, 'a line is reproduced')
print(f'five steps ahead: {forecast:g}')
```

```text
five steps ahead: 111
```

### Answer

With two smoothed numbers, level and slope. Over 10 steps Holt has a MAE of 2.74 where simple smoothing has 3.92: a flat forecast falls behind a trend.

## Limits

The line goes on for ever, whatever the horizon (4.5). Just after a change of slope the method overshoots.

## Exercises

1. What is Holt with $\beta=0$?
2. Which parameter would you raise to react faster at a turning point, and at what price?

### Solutions

1. The slope stays at its first value for ever.
2. $\beta$; the slope then also follows noise.

## Summary

- Two states: level and slope.
- The forecast is a line from the current level.
