# 8.8 Regression with external variables

**Question.** Sales depend on the weather and on weekends. How to use that, and keep the memory too?

**You need:** 2.4, 7.7. **You get:** temperature, calendar and memory in one model.

## The idea

Regression on known inputs, with errors that follow a time series model:

$$y_t = \beta_0 + \beta^\top \mathbf z_t + u_t, \qquad u_t = \phi\, u_{t-1} + e_t \tag{1}$$

The inputs $\mathbf z_t$ explain what has a known cause; the autoregression keeps what is left over and persists. Ignoring the memory of $u_t$ leaves coefficients that are still reasonable but uncertainties that are much too small, and forecasts that waste information.

A simple estimate: least squares, then fit $\phi$ on the residuals, then least squares again on $y_t-\phi y_{t-1}$ against $\mathbf z_t - \phi\mathbf z_{t-1}$ (Cochrane and Orcutt, 1949).

To forecast $y$ we need the **future inputs**. The calendar is known; the temperature has to be forecast.

## The picture

**Simulated** daily sales with temperature and weekends.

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

sales, temp, weekend = column('sales.csv', 1), column('sales.csv', 2), column('sales.csv', 3)
plt.figure(figsize=(9, 5.5))
plt.subplot(2, 1, 1); plt.plot(np.arange(730), sales, color=BLUE, linewidth=0.8); plt.title('sales')
plt.subplot(2, 1, 2); plt.plot(np.arange(730), temp, color=ORANGE, linewidth=0.8); plt.title('temperature'); plt.xlabel('day')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Fit on the first 600 days, keeping 130 to test.

```python
n = 600
phi = 0.0
for step in range(4):
    X = np.array([np.full(n - 1, 1 - phi), temp[1:n] - phi * temp[:n - 1], weekend[1:n] - phi * weekend[:n - 1]]).T
    beta = ols(X, sales[1:n] - phi * sales[:n - 1])
    u = sales[:n] - beta[0] - beta[1] * temp[:n] - beta[2] * weekend[:n]
    if step == 0:
        print(f'plain regression:    intercept {beta[0]:.1f}, per degree {beta[1]:.2f}, weekend {beta[2]:.1f}, r1 of residuals {acf(u, 1)[1]:.2f}')
    phi = acf(u, 1)[1]
print(f'with AR(1) errors:   intercept {beta[0]:.1f}, per degree {beta[1]:.2f}, weekend {beta[2]:.1f}, phi {phi:.2f}')
```

```text
plain regression:    intercept 50.2, per degree 2.00, weekend 15.2, r1 of residuals 0.69
with AR(1) errors:   intercept 49.0, per degree 2.06, weekend 15.4, phi 0.69
```

## Check

One day ahead on the last 130 days, and the same days forecast from day 599 with the temperature unknown (last year's value used as its forecast).

```python
def fitted(t, degrees):
    return beta[0] + beta[1] * degrees + beta[2] * weekend[t]

days = np.arange(600, 730)
mae = lambda f: np.mean(np.abs(sales[days] - f))
error = sales[days - 1] - fitted(days - 1, temp[days - 1])
last = sales[599] - fitted(599, temp[599])
print(f'one day ahead:  regression {mae(fitted(days, temp[days])):.1f}, plus memory {mae(fitted(days, temp[days]) + phi * error):.1f}, naive {mae(sales[days - 1]):.1f}')
print(f'from day 599:   true temperature {mae(fitted(days, temp[days]) + phi ** (days - 599) * last):.1f}, last year\'s temperature {mae(fitted(days, temp[days - 365]) + phi ** (days - 599) * last):.1f}')
check(mae(fitted(days, temp[days]) + phi * error) < mae(fitted(days, temp[days])), 'the memory helps one day ahead')
```

```text
one day ahead:  regression 4.8, plus memory 4.3, naive 8.2
from day 599:   true temperature 4.9, last year's temperature 7.9
```

### Answer

Put the known causes in a regression and give the errors a memory. About 2 units per degree and 15 per weekend, with $\phi=0.69$. One day ahead the memory cuts the error from 4.8 to 4.3 (naive: 8.2). Over the whole test period the model with the true temperature errs by 4.9, with last year\'s temperature by 7.9: most of the difficulty is then the weather. (On a first test of only 30 days the memory seemed to hurt: so short a window proves nothing.)

## Limits

A backtest that uses the observed temperature overstates what will be achieved: use the forecast that would have been available (2.8). Effects need not be linear: heating and cooling both raise demand.

## Exercises

1. How would you code the day of the week?
2. What happens to the temperature coefficient if the season is also in the errors?

### Solutions

1. Six indicator columns, one day being the reference.
2. It takes more of the seasonal movement, or loses it, and becomes less reliable: temperature and season are nearly the same signal.

## Summary

- Known causes in the regression, memory in the errors.
- Future inputs must be forecast too.
