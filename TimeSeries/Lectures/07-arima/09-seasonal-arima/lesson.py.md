# 7.9 Seasonal ARIMA

**Question.** The season is there, but it is not the same every year. How does ARIMA handle it?

**You need:** 7.4, 5.1. **You get:** ARIMA for a season that changes.

## The idea

Add a second set of differences and coefficients at the seasonal lag $m$, **ARIMA(p,d,q)(P,D,Q)$_m$**:

$$\phi(B)\,\Phi(B^m)\,(1-B)^d(1-B^m)^D y_t = \theta(B)\,\Theta(B^m)\,e_t \tag{1}$$

The polynomials **multiply**, so few coefficients reach far. The best known member, from Box and Jenkins' airline data, is $(0,1,1)(0,1,1)_{12}$:

$$(1-B)(1-B^{12})y_t = (1+\theta B)(1+\Theta B^{12})e_t \tag{2}$$

two coefficients that produce an MA with terms at lags 1, 12 and 13. It tracks a trend and a season that both drift.

## The picture

**Simulated** monthly data from (2) with $\theta=-0.4$, $\Theta=-0.6$: the series, and after both differences.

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

y = column('airline.csv', 1)
d = np.diff(y)
w = d[12:] - d[:-12]
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(np.arange(144), y, color=BLUE); plt.title('y')
correlogram((2, 1, 2), acf(w, 24), len(w), 'ACF after both differences')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Fit on the first ten years and forecast the last two. The library maximises the exact likelihood; the Python twin uses the **conditional sum of squares** (shocks before the start set to zero), so the coefficients differ a little.

```python
train, test = y[:120], y[120:]
d = np.diff(train)
w = d[12:] - d[:-12]

def shocks(theta, big):
    e = [0.0] * len(w)
    for t, value in enumerate(w.tolist()):
        v = value
        if t >= 1:
            v -= theta * e[t - 1]
        if t >= 12:
            v -= big * e[t - 12]
        if t >= 13:
            v -= theta * big * e[t - 13]
        e[t] = v
    return e

theta, big = search(lambda p: -sum(v * v for v in shocks(p[0], p[1])), [0.0, 0.0], 0.95)
history, e = train.tolist(), [0.0] * 13 + shocks(theta, big)
for h in range(24):
    t = len(history)
    e.append(0.0)
    history.append(history[t - 1] + history[t - 12] - history[t - 13] + theta * e[t - 1] + big * e[t - 12] + theta * big * e[t - 13])
forecast = np.array(history[120:])
naive = np.concatenate([train[-12:], train[-12:]])
print(f'theta = {theta:.3f}, seasonal theta = {big:.3f}')
print(f'MAE over 24 months: seasonal ARIMA {np.mean(np.abs(test - forecast)):.2f}, seasonal naive {np.mean(np.abs(test - naive)):.2f}')
plt.figure(figsize=(9, 4.2)); plt.plot(np.arange(144), y, color=GRAY, label='data'); plt.plot(np.arange(120, 144), forecast, color=BLUE, linewidth=2, label='forecast'); plt.legend(loc='upper left'); plt.xlabel('month')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
theta = -0.453, seasonal theta = -0.512
MAE over 24 months: seasonal ARIMA 2.66, seasonal naive 10.04
```

## Check

The multiplied MA has exactly the terms of (2).

```python
product = np.zeros(14)
for i, a in ((0, 1.0), (1, theta)):
    for j, b in ((0, 1.0), (12, big)):
        product[i + j] += a * b
check(np.all(product[2:12] == 0) and abs(product[13] - theta * big) < 1e-12, 'product of the polynomials')
print(f'lag 1 {product[1]:.3f}, lag 12 {product[12]:.3f}, lag 13 {product[13]:.3f}')
```

```text
lag 1 -0.453, lag 12 -0.512, lag 13 0.232
```

### Answer

With two differences and two MA coefficients. The fit on ten years finds $\theta=-0.44$ and $\Theta=-0.53$ (recipe −0.4 and −0.6); over the next two years its mean absolute error is 2.6, against 10.0 for the seasonal naive forecast.

## Limits

Ten years give only nine seasonal differences per month: seasonal coefficients are uncertain. Multiplicative data needs a log first (1.13). Long periods, such as 8760 hours, are out of reach: use other tools.

## Exercises

1. How many observations are lost by $(1-B)(1-B^{12})$?
2. Which simple forecast is ARIMA(0,0,0)(0,1,0)$_{12}$?

### Solutions

1. 13.
2. The seasonal naive forecast.

## Summary

- Differences and coefficients at the season too.
- The airline model: two numbers.
