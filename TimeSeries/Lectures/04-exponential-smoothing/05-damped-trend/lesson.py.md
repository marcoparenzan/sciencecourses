# 4.5 The damped trend

**Question.** Should a recent climb be extended for ever?

**You need:** 4.4. **You get:** a trend that fades with the horizon.

## The idea

Gardner and McKenzie (1985) add a factor $0<\phi<1$ that shrinks the slope at every step:

$$\hat y_{t|t-1} = \ell_{t-1} + \phi\, b_{t-1} \tag{1}$$
$$\hat y_{T+h} = \ell_T + (\phi + \phi^2 + \dots + \phi^h)\, b_T \;\xrightarrow{h\to\infty}\; \ell_T + \frac{\phi}{1-\phi}\, b_T \tag{2}$$

The forecast bends and flattens towards a finite value. $\phi=1$ is Holt; $\phi=0$ forgets the slope at once.

Damping is a modest assumption with a good record: few things grow at the same rate for ever. Typical values lie between 0.8 and 0.98.

## The picture

A **simulated** adoption curve that slows down. Fit on the first 60 points, forecast 60.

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

y, t = column('saturating.csv', 1), np.arange(120)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, color=GRAY, label='data')
for phi, color in ((1.0, ORANGE), (0.98, BLUE), (0.9, GREEN)):
    _, level, slope = holt(y[:60], 0.4, 0.2, phi)
    plt.plot(t[60:], holt_path(level, slope, 60, phi), color=color, linewidth=2, label=f'phi {phi}')
plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for phi in (1.0, 0.98, 0.9, 0.5):
    _, level, slope = holt(y[:60], 0.4, 0.2, phi)
    f = holt_path(level, slope, 60, phi)
    print(f'phi {phi:g}: at 60 steps {f[-1]:6.1f}, MAE {np.mean(np.abs(y[60:] - f)):.2f}')
```

```text
phi 1: at 60 steps  102.6, MAE 2.03
phi 0.98: at 60 steps   93.3, MAE 3.07
phi 0.9: at 60 steps   85.6, MAE 7.62
phi 0.5: at 60 steps   84.0, MAE 9.04
```

## Check

Far ahead the damped forecast must reach the limit of equation (2).

```python
_, level, slope = holt(y[:60], 0.4, 0.2, 0.9)
far, limit = holt_path(level, slope, 500, 0.9)[-1], level + 0.9 * slope / 0.1
print(f'forecast at 500 steps {far:.3f}, limit {limit:.3f}')
check(abs(far - limit) < 1e-9, 'the limit')
```

```text
forecast at 500 steps 85.572, limit 85.572
```

### Answer

Not automatically, and not never. Here the linear trend happens to do best: at 60 steps it reaches 102.6 with MAE 2.03, while $\phi=0.98$ stops at 93.3 (MAE 3.07) and $\phi=0.9$ at 85.6 (MAE 7.62). The slope estimated at step 60 was already small, and damping cut what little was left. Damping is a good habit, not a law.

## Limits

The ceiling of the damped forecast comes from $\phi$ and the last slope, not from knowledge of the process. A true saturation level, if known, is better used directly.

## Exercises

1. With $\phi=0.9$ and $b_T=1$, how far above $\ell_T$ can the forecast go?
2. Why does damping matter little at $h=1$?

### Solutions

1. $0.9/0.1 = 9$ units.
2. At one step only $\phi\,b$ is used, and $\phi$ is near 1.

## Summary

- $\phi$ makes the trend fade.
- Often safer than a straight line at long horizons, and to be tested like any other choice.
