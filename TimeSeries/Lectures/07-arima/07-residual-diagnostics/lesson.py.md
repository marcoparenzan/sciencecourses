# 7.7 Looking at the residuals

**Question.** The model is fitted. Has it taken everything predictable out of the series?

**You need:** 7.6, 3.7. **You get:** the test a model must pass.

## The idea

If the model is right, its one-step errors are **white noise**. Look at

1. the residuals in time: no drift, no change of spread, no isolated giants;
2. their ACF: no bar far outside $\pm1.96/\sqrt n$;
3. the **Ljung-Box** statistic on the first $h$ lags,

$$Q = n(n+2)\sum_{k=1}^{h}\frac{r_k^2}{n-k} \tag{1}$$

which for white noise follows a $\chi^2$ with $h-m$ degrees of freedom, $m$ being the number of fitted coefficients;
4. their histogram, if intervals will assume normality (10.2).

Passing does not prove the model right. Failing proves something is missing.

## The picture

Fit an AR(1), which is too simple, and an ARMA(1,1).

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

a = residuals(y, *fit_arma(y, 1))[1:]
b = residuals(y, *fit_arma(y, 2))[1:]
plt.figure(figsize=(9, 4.2))
correlogram((1, 2, 1), acf(a, 12), len(a), 'residuals of AR(1)')
correlogram((1, 2, 2), acf(b, 12), len(b), 'residuals of ARMA(1,1)')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, e, limit in (('AR(1)', a, 19.7), ('ARMA(1,1)', b, 18.3)):
    print(f'{name:<9} r1 = {acf(e, 1)[1]:.3f}, Ljung-Box Q = {ljung_box(e, 12):.1f} (5 % limit {limit})')
```

```text
AR(1)     r1 = 0.302, Ljung-Box Q = 104.6 (5 % limit 19.7)
ARMA(1,1) r1 = -0.006, Ljung-Box Q = 10.8 (5 % limit 18.3)
```

## Check

And the shape: for normal errors about 95 % lie within 1.96 standard deviations.

```python
share = np.mean(np.abs(b) <= 1.96 * b.std())
print(f'{100 * share:.1f} % of the residuals inside 1.96 sd')
check(abs(share - 0.95) < 0.03, 'about 95 %')
```

```text
94.8 % of the residuals inside 1.96 sd
```

### Answer

AR(1) leaves a correlation of 0.30 at lag 1 and fails Ljung-Box badly. ARMA(1,1) leaves nothing ($r_1=-0.003$, $p=0.37$), with about 95 % of its residuals within 1.96 standard deviations.

## Limits

Residuals look better than future errors, because the coefficients were chosen on them. A backtest (2.7) is still needed. With very long series the test rejects for tiny, useless correlations.

## Exercises

1. Why subtract the number of fitted coefficients from the degrees of freedom?
2. The residual ACF has one bar at lag 7: what would you try?

### Solutions

1. Fitting removes some correlation by construction.
2. A term at lag 7: perhaps a weekly season.

## Summary

- Good residuals are white.
- ACF and Ljung-Box, then the backtest.
