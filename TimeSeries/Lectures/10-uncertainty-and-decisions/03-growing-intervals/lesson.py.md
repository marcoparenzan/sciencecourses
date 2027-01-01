# 10.3 Intervals that grow with the horizon

**Question.** Is the interval twenty steps ahead as wide as the one for tomorrow?

**You need:** 10.2, 7.4. **You get:** why the far future is wider.

## The idea

No: errors accumulate. For an ARIMA written as $y_t = \sum_j \psi_j e_{t-j}$ the $h$-step error has

$$\sigma_h = \sigma\sqrt{\psi_0^2+\psi_1^2+\dots+\psi_{h-1}^2} \tag{1}$$

- for a **stationary** model the $\psi_j$ fade and $\sigma_h$ levels off at the spread of the series;
- for a **random walk** all $\psi_j=1$ and $\sigma_h = \sigma\sqrt h$: it grows for ever.

For simple benchmarks the rules are short: naive $\sigma\sqrt h$, seasonal naive $\sigma\sqrt{k}$ with $k$ the number of seasons ahead.

A fan chart shows several levels at once.

## The picture

The ARIMA(1,1,1) of 7.4 with 50 %, 80 % and 95 % intervals.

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

y = column('integrated.csv', 1)
w = np.diff(y)

def shocks(phi, theta):
    e = [0.0] * len(w)
    v = w.tolist()
    for t in range(1, len(v)):
        e[t] = v[t] - phi * v[t - 1] - theta * e[t - 1]
    return np.array(e)

best, phi, theta, width = np.inf, 0.0, 0.0, 0.9
for _ in range(6):
    for a in phi + width * np.linspace(-1, 1, 7):
        for b in theta + width * np.linspace(-1, 1, 7):
            if abs(a) < 0.99 and abs(b) < 0.99:
                s = np.sum(shocks(a, b) ** 2)
                if s < best:
                    best, ba, bb = s, a, b
    phi, theta, width = ba, bb, width / 3
sigma = np.sqrt(best / len(w))
forecast, last, shock, level = [], w[-1], shocks(phi, theta)[-1], y[-1]
for h in range(30):
    last, shock = phi * last + theta * shock, 0.0
    level += last
    forecast.append(level)
forecast = np.array(forecast)
psi, ar = [], [1 + phi, -phi]
for h in range(30):
    value = 1.0 if h == 0 else (theta if h == 1 else 0.0)
    for i in (1, 2):
        if i <= h:
            value += ar[i - 1] * psi[h - i]
    psi.append(value)
se = sigma * np.sqrt(np.cumsum(np.array(psi) ** 2))
x = np.arange(400, 430)
plt.figure(figsize=(9, 4.5)); plt.plot(np.arange(300, 400), y[300:], color=GRAY)
for z in (1.96, 1.2816, 0.6745):
    plt.fill_between(x, forecast - z * se, forecast + z * se, color=BLUE, alpha=0.18)
plt.plot(x, forecast, color=BLUE, linewidth=2); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for h in (1, 5, 10, 30):
    print(f'h = {h:2}: forecast {forecast[h - 1]:.1f}, sigma {se[h - 1]:.2f}, ratio to one step {se[h - 1] / se[0]:.1f}')
```

```text
h =  1: forecast 314.3, sigma 0.98, ratio to one step 1.0
h =  5: forecast 312.9, sigma 5.25, ratio to one step 5.4
h = 10: forecast 312.7, sigma 8.93, ratio to one step 9.1
h = 30: forecast 312.7, sigma 17.31, ratio to one step 17.7
```

## Check

Simulate many futures of a random walk and compare their spread with $\sqrt h$.

```python
ends = np.random.default_rng(6).normal(size=(4000, 25)).sum(axis=1)
sd = np.sqrt(np.mean(ends ** 2))
print(f'spread after 25 steps {sd:.2f}, square root of 25 = 5')
check(abs(sd - 5) < 0.2, 'square root law')
```

```text
spread after 25 steps 4.98, square root of 25 = 5
```

### Answer

Far wider. One step ahead $\sigma$ is 0.98; five steps 5.2, thirty steps 17: errors of an integrated series accumulate, faster than $\sqrt h$ at first because of the memory in the differences. This fit has no drift term, so its forecast is flat (compare 7.4).

## Limits

Formula (1) treats the parameters and the model as known: real intervals should be wider still, and those from software are usually too narrow at long horizons.

## Exercises

1. What is $\sigma_h$ for white noise around a mean?
2. For an AR(1) with $\phi=0.8$, what does $\sigma_h/\sigma$ tend to?

### Solutions

1. Constant, the standard deviation of the series.
2. $1/\sqrt{1-0.64}=1.67$.

## Summary

- Uncertainty accumulates.
- It levels off only for stationary series.
