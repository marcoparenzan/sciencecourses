# 4.1 Weights that fade

**Question.** Should a value from a year ago count as much as yesterday's?

**You need:** 2.2. **You get:** weighted averages of the past.

## The idea

The mean gives every past value the weight $1/n$; the naive forecast gives all of it to the last one. In between, weights that **fade** with age:

$$\hat y_{T+1} = \sum_{j=0}^{T-1} w_j\, y_{T-j}, \qquad w_j = \alpha(1-\alpha)^j \tag{1}$$

with $0<\alpha\le1$. Each step back multiplies the weight by $1-\alpha$. The sum of all weights is $1-(1-\alpha)^T$, close to 1 once the series is long.

The **half-life**, the age at which a weight has halved, is $\ln(1/2)/\ln(1-\alpha)$. A large $\alpha$ reacts fast and follows noise; a small one is calm and slow.

A moving average over the last $w$ values is the other common choice: equal weights, then a cliff. An old outlier leaves it all at once.

## The picture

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

age = np.arange(40)
plt.figure(figsize=(9, 4.2))
for a, color in ((0.1, BLUE), (0.3, GREEN), (0.7, ORANGE)):
    plt.plot(age, a * (1 - a) ** age, 'o-', color=color, markersize=3, label=f'alpha {a}')
plt.plot(age, np.where(age < 10, 0.1, 0.0), '--', color=GRAY, label='moving average of 10')
plt.xlabel('age of the value, steps'); plt.ylabel('weight'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for a in (0.1, 0.3, 0.7):
    print(f'alpha {a}: sum of 40 weights {np.sum(a * (1 - a) ** age):.4f}, half-life {np.log(0.5) / np.log(1 - a):.1f} steps')
```

```text
alpha 0.1: sum of 40 weights 0.9852, half-life 6.6 steps
alpha 0.3: sum of 40 weights 1.0000, half-life 1.9 steps
alpha 0.7: sum of 40 weights 1.0000, half-life 0.6 steps
```

## Check

The sum of the first 40 weights must be $1-(1-\alpha)^{40}$.

```python
for a in (0.1, 0.3, 0.7):
    check(abs(np.sum(a * (1 - a) ** age) - (1 - (1 - a) ** 40)) < 1e-12, 'geometric sum')
print('checked')
```

```text
checked
```

### Answer

No, if the series moves. With weights $\alpha(1-\alpha)^j$ the age at which a value counts half is 6.6 steps for $\alpha=0.1$, 1.9 for 0.3 and 0.6 for 0.7.

## Limits

Fading weights alone follow the level. A trend or a season needs more (4.4, 4.6).

## Exercises

1. What does $\alpha=1$ give?
2. Which $\alpha$ has a half-life of 10 steps?

### Solutions

1. The naive forecast.
2. $\alpha = 1-2^{-1/10} \approx 0.067$.

## Summary

- Recent values count more, geometrically.
- $\alpha$ sets how fast the past is forgotten.
