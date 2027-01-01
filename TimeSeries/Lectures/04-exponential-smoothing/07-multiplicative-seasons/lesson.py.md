# 4.7 Multiplicative seasons

**Question.** What if the swing of the season grows with the level?

**You need:** 4.6, 1.3. **You get:** Holt-Winters with a season in percent.

## The idea

Replace the differences of 4.6 by **ratios**:

$$\ell_t = \alpha\,\frac{y_t}{s_{t-m}} + (1-\alpha)(\ell_{t-1}+b_{t-1}), \qquad s_t = \gamma\,\frac{y_t}{\ell_{t-1}+b_{t-1}} + (1-\gamma)\, s_{t-m} \tag{1}$$
$$\hat y_{T+h} = (\ell_T + h\, b_T)\; s_{T+h-m\lceil h/m\rceil} \tag{2}$$

Now $s=1.25$ means "25 % above the level". It needs positive values.

The other road is to take logarithms and use the additive method (1.3). The two are close but not equal: the multiplicative method keeps a trend that is linear in $y$, the logarithm one that is linear in $\log y$, that is exponential.

## The picture

The **simulated** monthly series of lesson 1.3. The last two years are forecast three ways.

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

y, t = column('monthly.csv', 1), np.arange(120)
add = holt_winters(y[:96], 12, 0.3, 0.05, 0.2, 24)[1]
mul = holt_winters(y[:96], 12, 0.3, 0.05, 0.2, 24, multiplicative=True)[1]
log = np.exp(holt_winters(np.log(y[:96]), 12, 0.3, 0.05, 0.2, 24)[1])
plt.figure(figsize=(9, 4.5)); plt.plot(t[60:], y[60:], color=GRAY, label='data')
for f, color, name in ((add, ORANGE, 'additive'), (mul, BLUE, 'multiplicative'), (log, GREEN, 'additive on logs')):
    plt.plot(t[96:], f, color=color, linewidth=2, label=name)
plt.legend(loc='upper left'); plt.xlabel('month')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print('MAPE: ' + ', '.join(f'{n} {100 * np.mean(np.abs((y[96:] - f) / y[96:])):.1f}' for n, f in (('additive', add), ('multiplicative', mul), ('logs', log))))
```

```text
MAPE: additive 8.4, multiplicative 2.6, logs 3.6
```

## Check

A constant level times a season must be reproduced exactly.

```python
shape = np.array([0.8, 1.1, 1.3, 0.8])
series = 100 * shape[np.arange(40) % 4]
fitted, f = holt_winters(series, 4, 0.3, 0.2, 0.1, 4, multiplicative=True)
check(np.sum((series - fitted) ** 2) < 1e-18 and abs(f[2] - 130) < 1e-9, 'exact')
print('next four: ' + ' '.join(f'{v:.1f}' for v in f))
```

```text
next four: 80.0 110.0 130.0 80.0
```

### Answer

Use ratios. On the series whose swing grows, the MAPE over two years is 8.4 with an additive season, 2.6 with a multiplicative one and 3.6 with additive smoothing of the logarithm.

## Limits

Values near zero make the ratios explode. With a falling series the linear trend may cross zero far ahead.

## Exercises

1. Why can the multiplicative method not handle a zero?
2. Which of the three assumes that growth is exponential?

### Solutions

1. A zero gives a season index of zero, and later a division by it.
2. The one on logarithms.

## Summary

- A season in percent: ratios instead of differences.
- Logarithms are the other road.
