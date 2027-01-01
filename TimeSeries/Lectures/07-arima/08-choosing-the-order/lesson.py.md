# 7.8 Choosing the order

**Question.** Which $p$ and $q$?

**You need:** 7.7, 3.9. **You get:** AICc to choose p and q.

## The idea

More coefficients always raise the likelihood of the data used to fit. The price is set by an **information criterion** (3.9):

$$\mathrm{AIC} = 2k - 2\ln L, \qquad \mathrm{AICc} = \mathrm{AIC} + \frac{2k(k+1)}{n-k-1} \tag{1}$$

The smallest wins. Fit all pairs up to a modest limit, take the best, and check its residuals (7.7).

Two warnings. Compare only models with the **same $d$** and the same data: differencing changes what is being explained. And values within about 2 of the best are equally supported: prefer the simpler one.

## The picture

AICc for all $p,q\le3$, relative to the best.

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

y = column('arma11.csv', 1)
centred = y - y.mean()

def ar_aicc(p):
    """AICc of AR(p) from least squares on a common sample: an approximation to the exact likelihood."""
    X = np.array([np.concatenate([[1.0], y[t - p:t][::-1]]) for t in range(12, len(y))])
    b = np.linalg.lstsq(X, y[12:], rcond=None)[0]
    n, k = len(y) - 12, p + 2
    s2 = np.mean((y[12:] - X @ b) ** 2)
    return n * (np.log(2 * np.pi * s2) + 1) + 2 * k + 2 * k * (k + 1) / (n - k - 1)

values = {p: ar_aicc(p) for p in range(1, 9)}
best = min(values.values())
print('pure autoregressions, AICc minus the best AR:')
for p in values:
    print(f'p={p} {values[p] - best:7.1f}')
```

```text
pure autoregressions, AICc minus the best AR:
p=1   108.0
p=2    24.8
p=3     8.0
p=4     4.8
p=5     0.0
p=6     1.6
p=7     2.1
p=8     0.2
```

## Compute

```python
mean = y.mean()
phi, theta = search(lambda p: loglik11(centred, p[0], p[1])[0], [0.0, 0.0], 0.95)
n, k = len(y), 4
aicc11 = 2 * k - 2 * loglik11(centred, phi, theta)[0] + 2 * k * (k + 1) / (n - k - 1)
e = residuals(y, mean * (1 - phi), [phi], [theta])[1:]
print(f'ARMA(1,1): AICc {aicc11:.1f}, Ljung-Box Q = {ljung_box(e, 12):.1f} (5 % limit 18.3)')
```

```text
ARMA(1,1): AICc 1739.3, Ljung-Box Q = 10.8 (5 % limit 18.3)
```

## Check

The chosen model against the next ones on the last 100 values, one step ahead.

```python
for name, orders in (('ARMA(1,0)', 1), ('ARMA(1,1)', 2)):
    e = residuals(y, *fit_arma(y[:500], orders))[500:]
    print(f'{name}: RMSE of the last 100 one-step forecasts {np.sqrt(np.mean(e * e)):.3f}')
```

```text
ARMA(1,0): RMSE of the last 100 one-step forecasts 1.308
ARMA(1,1): RMSE of the last 100 one-step forecasts 1.131
```

### Answer

AICc picks $p=1$, $q=1$, the orders of the recipe (1739.3); ARMA(1,2) and ARMA(2,1) are only 1.9 behind, and the simpler one wins. On the last 100 values it also forecasts best: 1.131 against 1.308 for AR(1) and 1.165 for ARMA(3,3). The Python twin shows the parsimony argument from the other side: pure autoregressions need five lags to compete.

## Limits

A criterion ranks the candidates offered to it; it says nothing about those left out. Large automatic searches find lucky combinations.

## Exercises

1. Why can AIC of $d=0$ and $d=1$ models not be compared?
2. Which penalises more heavily on long series, AIC or BIC ($k\ln n$)?

### Solutions

1. They model different data ($y$ and $\nabla y$).
2. BIC, as soon as $\ln n>2$.

## Summary

- Likelihood minus a price per parameter.
- Same data, same $d$, then check residuals.
