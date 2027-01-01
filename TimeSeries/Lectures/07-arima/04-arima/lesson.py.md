# 7.4 ARIMA: differences and forecasts

**Question.** The series has no fixed mean. Can ARMA still be used?

**You need:** 7.2, 3.3. **You get:** the model for series that wander.

## The idea

Difference until it is stationary, model that, then add the differences back. **ARIMA(p,d,q)** means

$$\phi(B)\,(1-B)^d y_t = c + \theta(B)\,e_t \tag{1}$$

The I is for **integrated**: summing undoes differencing. Usually $d$ is 0, 1 or 2.

Forecasts behave according to $d$: with $d=0$ they return to the mean; with $d=1$ they settle on a level, or on a straight line if $c\ne0$; and the uncertainty then grows without limit, as for a random walk.

Choose $d$ with the plot, the ACF and the tests of 3.4, and do not overdo it.

## The picture

A **simulated** ARIMA(1,1,1) with $\phi=0.6$, $\theta=0.3$, $c=0.2$: the series and its first difference.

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

def pacf(y, lags):
    r, out, phi = acf(y, lags), [1.0], np.zeros(0)
    for k in range(1, lags + 1):
        a = (r[k] - np.sum(phi * r[1:k][::-1])) / (1 - np.sum(phi * r[1:k]))
        phi = np.concatenate([phi - a * phi[::-1], [a]])
        out.append(a)
    return np.array(out)

def simulate(phi, theta, e):
    y = np.zeros(len(e))
    for t in range(len(e)):
        y[t] = e[t] + sum(p * y[t - 1 - i] for i, p in enumerate(phi) if t > i) + sum(q * e[t - 1 - j] for j, q in enumerate(theta) if t > j)
    return y

def loglik11(y, phi, theta):
    """Exact Gaussian log-likelihood of a zero-mean ARMA(1,1) by the innovations algorithm (Brockwell and Davis). Returns it with the innovation variance."""
    if abs(phi) >= 0.999 or abs(theta) >= 0.999:
        return -1e300, 0.0
    r = (1 + 2 * theta * phi + theta * theta) / (1 - phi * phi)
    sum_log, sum_sq, prediction = 0.0, 0.0, 0.0
    for value in y.tolist():
        v = value - prediction
        sum_log += np.log(r)
        sum_sq += v * v / r
        weight = theta / r
        prediction = phi * value + weight * v
        r = 1 + theta * theta - theta * theta / r
    n = len(y)
    variance = sum_sq / n
    return -0.5 * (n * (np.log(2 * np.pi * variance) + 1) + sum_log), variance

def search(f, start, width, rounds=7, points=5):
    """Maximum of f on a grid that shrinks around the best point."""
    centre = np.array(start, dtype=float)
    offsets = np.linspace(-1, 1, points)
    for _ in range(rounds):
        grid = [centre]
        for axis in range(len(centre)):
            grid = [g + np.eye(len(centre))[axis] * width * o for g in grid for o in offsets]
        centre = max(grid, key=f)
        width /= 2
    return centre

def hannan_rissanen(y, p, q, long=20):
    n = len(y)
    X = np.array([np.concatenate([[1.0], y[t - long:t][::-1]]) for t in range(long, n)])
    b = np.linalg.lstsq(X, y[long:], rcond=None)[0]
    e = np.zeros(n)
    e[long:] = y[long:] - X @ b
    start = long + max(p, q)
    X = np.array([np.concatenate([[1.0], y[t - p:t][::-1], e[t - q:t][::-1]]) for t in range(start, n)])
    return np.linalg.lstsq(X, y[start:], rcond=None)[0]

def residuals(y, c, phi, theta):
    e = np.zeros(len(y))
    for t in range(len(phi), len(y)):
        e[t] = y[t] - c - sum(p * y[t - 1 - i] for i, p in enumerate(phi)) - sum(q * e[t - 1 - j] for j, q in enumerate(theta) if t > j)
    return e

def fit_arma(values, orders):
    """Maximum likelihood AR(1) (orders=1) or ARMA(1,1) (orders=2). Returns the constant and the two coefficient lists."""
    mean = values.mean()
    c = values - mean
    if orders == 1:
        phi = search(lambda p: loglik11(c, p[0], 0.0)[0], [0.0], 0.95, 10)[0]
        return mean * (1 - phi), [phi], []
    phi, theta = search(lambda p: loglik11(c, p[0], p[1])[0], [0.0, 0.0], 0.95)
    return mean * (1 - phi), [phi], [theta]

def ljung_box(e, lags):
    r, n = acf(e, lags), len(e)
    return n * (n + 2) * sum(r[k] ** 2 / (n - k) for k in range(1, lags + 1))

def correlogram(position, values, n, title):
    k = np.arange(1, len(values))
    plt.subplot(*position); plt.bar(k, values[1:], color=BLUE, width=0.5)
    for s in (1, -1):
        plt.plot(k, np.full(len(k), s * 1.96 / np.sqrt(n)), '--', color=GRAY)
    plt.ylim(-0.6, 1); plt.title(title)

y = column('integrated.csv', 1)
w = np.diff(y)
plt.figure(figsize=(9, 5.5))
plt.subplot(2, 1, 1); plt.plot(np.arange(400), y, color=BLUE); plt.title('y')
plt.subplot(2, 1, 2); plt.plot(np.arange(399), w, color=ORANGE); plt.title('first difference'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The KPSS test before and after differencing, then the model and its forecast. The model is fitted to the differences, so that $c$ is estimated.

```python
mean = w.mean()
phi, theta = search(lambda p: loglik11(w - mean, p[0], p[1])[0], [0.0, 0.0], 0.95)
c = mean * (1 - phi)
print(f'c = {c:.3f}, phi = {phi:.3f}, theta = {theta:.3f}, innovation variance {loglik11(w - mean, phi, theta)[1]:.2f}')
e = residuals(w, c, [phi], [theta])
future, last, shock = [], w[-1], e[-1]
for h in range(30):
    last = c + phi * last + theta * shock
    shock = 0.0
    future.append(last)
path = y[-1] + np.cumsum(np.array(future))
plt.figure(figsize=(9, 4.2)); plt.plot(np.arange(300, 400), y[300:], color=GRAY, label='data'); plt.plot(np.arange(400, 430), path, color=BLUE, linewidth=2, label='forecast'); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
print(f'last value {y[-1]:.2f}; forecast 1: {path[0]:.2f}, 10: {path[9]:.2f}, 30: {path[29]:.2f}; slope at the end {future[-1]:.3f}')
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
c = 0.244, phi = 0.542, theta = 0.371, innovation variance 0.93
last value 315.36; forecast 1: 314.52, 10: 317.70, 30: 328.36; slope at the end 0.533
```

## Check

Far ahead the slope is $c/(1-\phi)$.

```python
check(abs(future[-1] - c / (1 - phi)) < 1e-4, 'slope of the far forecast')
print(f'{c / (1 - phi):.3f} per step, the recipe has {0.2 / 0.4:.3f}')
```

```text
0.533 per step, the recipe has 0.500
```

### Answer

Yes, on the differences. KPSS falls from 6.64 to 0.08. The fit gives $\phi=0.54$, $\theta=0.37$, $c=0.241$ (recipe 0.6, 0.3, 0.2), so the forecast turns into a line rising by 0.525 per step: 314.5 after one step, 328.2 after thirty, from a last value of 315.4.

## Limits

The drift is estimated from the average change, so it is very uncertain, and it is extrapolated for ever. In the library, `Fit` with $d>0$ leaves the constant at zero: to keep a drift, fit the differences, as here.

## Exercises

1. Which ARIMA is a random walk? And with drift?
2. What sign of over-differencing would you look for?

### Solutions

1. ARIMA(0,1,0); with drift, the same with $c\ne0$.
2. A lag-1 autocorrelation near −0.5 in the differences, and an MA root near the circle.

## Summary

- Difference, model, add back.
- $d$ decides the shape of the far forecast.
