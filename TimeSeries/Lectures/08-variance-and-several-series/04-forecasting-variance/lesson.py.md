# 8.4 Forecasting the variance

**Question.** How uncertain is tomorrow, and how uncertain is a day three weeks ahead?

**You need:** 8.3. **You get:** intervals that widen and narrow with the times.

## The idea

One step ahead the variance is known exactly from (1) of 8.3. Further ahead

$$\sigma^2_{T+h} = \bar\sigma^2 + (\alpha+\beta)^{h-1}\left(\sigma^2_{T+1}-\bar\sigma^2\right) \tag{1}$$

it returns **geometrically** to the long run value $\bar\sigma^2$. The half life of a shock is $\ln 0.5/\ln(\alpha+\beta)$ steps.

So the interval for tomorrow, $\pm1.96\,\sigma_{T+1}$, is narrow in calm times and wide in agitated ones, while far ahead all forecasts agree.

## The picture

Forecasts of $\sigma$ from the calmest and from the wildest day.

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

def acf(y, lags):
    c = y - y.mean()
    return np.array([np.sum(c[k:] * c[:len(c) - k]) for k in range(lags + 1)]) / np.sum(c * c)

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def variances(e, omega, alpha, beta):
    """Conditional variances of GARCH(1,1), started at the mean square. The parameters may be arrays: one column per candidate."""
    v = np.mean(e * e) + 0 * (omega + alpha + beta)
    out = [v]
    for shock in e[:-1].tolist():
        v = omega + alpha * shock * shock + beta * v
        out.append(v)
    return np.array(out)

def garch_loglik(e, omega, alpha, beta):
    v = variances(e, omega, alpha, beta)
    square = (e * e).reshape([len(e)] + [1] * (v.ndim - 1))
    return -0.5 * np.sum(np.log(2 * np.pi * v) + square / v, axis=0)

def fit_garch(e):
    """Variance targeting: omega = s2 (1 - alpha - beta). Grid on (alpha, beta), refined."""
    s2 = np.mean(e * e)
    centre, width = np.array([0.25, 0.65]), 0.3
    best = -np.inf, 0.0, 0.0
    for _ in range(6):
        a = np.array([centre[0] + width * i / 5 for i in range(-5, 6) for j in range(-5, 6)])
        b = np.array([centre[1] + width * j / 5 for i in range(-5, 6) for j in range(-5, 6)])
        keep = (a > 0) & (b >= 0) & (a + b < 0.9999)
        a, b = a[keep], b[keep]
        ll = garch_loglik(e, s2 * (1 - a - b), a, b)
        i = np.argmax(ll)
        if ll[i] > best[0]:
            best = ll[i], a[i], b[i]
        centre, width = np.array([best[1], best[2]]), width / 3
    return s2 * (1 - best[1] - best[2]), best[1], best[2]

def correlogram(position, values, n, title):
    k = np.arange(1, len(values))
    plt.subplot(*position); plt.bar(k, values[1:], color=BLUE, width=0.5)
    for s in (1, -1):
        plt.plot(k, np.full(len(k), s * 1.96 / np.sqrt(n)), '--', color=GRAY)
    plt.title(title)

y = column('returns.csv', 1)
omega, alpha, beta = fit_garch(y)
v = variances(y, omega, alpha, beta)
calm, wild = np.argmin(v), np.argmax(v)

def forecast_variance(t, horizon):
    nxt = omega + alpha * y[t - 1] ** 2 + beta * v[t - 1]
    out = []
    for h in range(horizon):
        out.append(nxt)
        nxt = omega + (alpha + beta) * nxt
    return np.array(out)

h = np.arange(1, 61)
a, b = np.sqrt(forecast_variance(calm, 60)), np.sqrt(forecast_variance(wild, 60))
plt.figure(figsize=(9, 4.2)); plt.plot(h, a, color=BLUE, linewidth=2, label='from a calm day'); plt.plot(h, b, color=ORANGE, linewidth=2, label='from a wild day')
plt.plot(h, np.full(60, np.sqrt(omega / (1 - alpha - beta))), '--', color=GRAY, label='long run'); plt.legend(loc='upper right'); plt.xlabel('days ahead'); plt.ylabel('sigma')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print(f'sigma one day ahead: calm {a[0]:.2f}, wild {b[0]:.2f}; 60 days ahead {a[-1]:.2f} and {b[-1]:.2f}')
print(f'half life {np.log(0.5) / np.log(alpha + beta):.1f} days')
```

```text
sigma one day ahead: calm 0.70, wild 1.55; 60 days ahead 0.94 and 0.95
half life 8.4 days
```

## Check

How often does the next change fall outside $\pm1.96\,\sigma$? With a fixed width and with GARCH, in the calmest and wildest fifth of the days.

```python
fixed = np.sqrt(np.mean(y * y))
order = np.argsort(v)
quiet, loud = order[:300], order[-300:]
print(f'fixed width: calm days {100 * np.mean(np.abs(y[quiet]) > 1.96 * fixed):.1f} %, wild days {100 * np.mean(np.abs(y[loud]) > 1.96 * fixed):.1f} %')
print(f'GARCH width: calm days {100 * np.mean(np.abs(y[quiet]) > 1.96 * np.sqrt(v[quiet])):.1f} %, wild days {100 * np.mean(np.abs(y[loud]) > 1.96 * np.sqrt(v[loud])):.1f} %')
check(np.mean(np.abs(y[loud]) > 1.96 * np.sqrt(v[loud])) < np.mean(np.abs(y[loud]) > 1.96 * fixed), 'GARCH covers wild days better')
```

```text
fixed width: calm days 2.0 %, wild days 11.7 %
GARCH width: calm days 4.7 %, wild days 5.0 %
```

### Answer

Tomorrow the standard deviation is 0.70 from the calmest day and 1.55 from the wildest; sixty days ahead both are about 0.95 (half life 8.4 days). A fixed width is missed on 2.0 % of calm days and 11.7 % of wild ones; the GARCH width on 4.7 % and 5.0 %, close to the intended 5 % in both.

## Limits

The parameters were estimated on the whole series, so this check flatters the model; a fair test refits in a rolling origin (2.7). The variance forecast says nothing about the direction.

## Exercises

1. With persistence 0.95, what is the half life?
2. Why is the fixed width wrong in two opposite ways?

### Solutions

1. $\ln 0.5/\ln 0.95\approx13.5$ steps.
2. It is an average: too wide when calm, too narrow when wild.

## Summary

- Variance forecasts decay to the long run.
- Intervals follow the times.
