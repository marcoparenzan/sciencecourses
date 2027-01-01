# 3.7 Autoregression

**Question.** How do we forecast a series from its own last few values?

**You need:** 3.2. **You get:** the AR(p) model and its forecasts.

## The idea

An **autoregression** of order $p$ is a regression of the series on its own past:

$$y_t - \mu = \varphi_1(y_{t-1}-\mu) + \dots + \varphi_p(y_{t-p}-\mu) + e_t \tag{1}$$

with $e_t$ white noise. Yule introduced it in 1927 to describe sunspot numbers.

It is **stationary** when shocks die out: for AR(1) this means $|\varphi_1|<1$; in general all roots of $1-\varphi_1 z-\dots-\varphi_p z^p$ lie outside the unit circle.

Forecasts are made by using (1) with zero for the future shocks, feeding each forecast back in. For a stationary model they glide towards $\mu$: far ahead, the past no longer helps.

An AR(2) with $\varphi_2<0$ can **oscillate** without any fixed season: a cycle.

## The picture

A **simulated** AR(2) with $\varphi = (1.2, -0.5)$, and forecasts of 30 steps from three points.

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

def acf(v, lags):
    c = v - v.mean()
    return np.array([np.sum(c[k:] * c[:len(c) - k]) / np.sum(c * c) for k in range(lags + 1)])

def ljung_box(v, h):
    r, n = acf(v, h)[1:], len(v)
    return n * (n + 2) * np.sum(r ** 2 / (n - np.arange(1, h + 1)))

def ols(x, y):
    return np.linalg.lstsq(x, y, rcond=None)[0]

def lagged(v, p):
    return np.array([np.concatenate(([1.0], v[t - p:t][::-1])) for t in range(p, len(v))]), v[p:]

y, t = column('ar2.csv', 1), np.arange(600)
train = y[:450]
mu = train.mean()
r = acf(train, 2)
phi = np.linalg.solve(np.array([[1, r[1]], [r[1], 1]]), r[1:])

def forecast(past, h):
    values = list(past[-2:])
    for _ in range(h):
        values.append(mu + phi[0] * (values[-1] - mu) + phi[1] * (values[-2] - mu))
    return np.array(values[2:])

plt.figure(figsize=(9, 4.5)); plt.plot(t[350:], y[350:], color=GRAY, label='data')
for T in (450, 500, 550):
    plt.plot(t[T:T + 30], forecast(y[:T], 30), color=BLUE, linewidth=2)
plt.plot(t[350:], np.full(250, mu), '--', color=ORANGE, label='mean'); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
ar_error = np.mean([abs(y[T] - forecast(y[:T], 1)[0]) for T in range(450, 600)])
print(f'phi = ({phi[0]:.3f}, {phi[1]:.3f})  mean {mu:.2f}  MAE one step: AR {ar_error:.3f}, naive {np.mean(np.abs(np.diff(y[449:]))):.3f}')
```

```text
phi = (1.156, -0.454)  mean 9.78  MAE one step: AR 0.873, naive 0.995
```

## Check

The true values are $(1.2,-0.5)$ and a mean of $3/(1-1.2+0.5)=10$.

```python
check(abs(phi[0] - 1.2) < 0.1 and abs(phi[1] + 0.5) < 0.1 and abs(mu - 10) < 0.6, 'the recipe is recovered')
print(f'stationary: {np.all(np.abs(np.roots([1, -phi[0], -phi[1]])) < 1)}')
```

```text
stationary: True
```

### Answer

With an autoregression. Here $\varphi = (1.156, -0.454)$ and mean 9.78, close to the recipe; one step ahead its MAE is 0.873 against 0.995 for the naive forecast, in `float`, `double` and `Decimal64` alike.

## Limits

Linear: the effect of yesterday does not depend on how high yesterday was. And it needs stationarity: difference first otherwise (part 7).

## Exercises

1. What is the forecast of an AR(1) with $\varphi=0$?
2. Is $\varphi=(0.5, 0.6)$ stationary?

### Solutions

1. The mean.
2. No: $0.5+0.6 > 1$, shocks grow.

## Summary

- AR regresses the series on its past.
- Forecasts return to the mean.
