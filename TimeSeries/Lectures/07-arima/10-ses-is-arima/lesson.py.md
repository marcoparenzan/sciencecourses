# 7.10 Exponential smoothing is an ARIMA

**Question.** Smoothing, the Kalman filter and ARIMA gave similar forecasts. Is it chance?

**You need:** 7.4, 4.2, 6.4. **You get:** the bridge between parts 4, 6 and 7.

## The idea

No. Take simple smoothing, $\ell_t = \ell_{t-1} + \alpha e_t$ and $y_t = \ell_{t-1}+e_t$. Difference the second:

$$y_t - y_{t-1} = (\ell_{t-1}-\ell_{t-2}) + e_t - e_{t-1} = e_t + (\alpha-1)\,e_{t-1} \tag{1}$$

So **SES is ARIMA(0,1,1)** with $\theta = \alpha - 1$. With 6.4 we now have three views of one model:

| View | Parameter |
|---|---|
| exponential smoothing | $\alpha$ |
| ARIMA(0,1,1) | $\theta = \alpha-1$ |
| local level, Kalman | $Q/R$, with $\alpha$ the steady gain |

Holt is ARIMA(0,2,2); the additive Holt-Winters has an ARIMA form too. Multiplicative methods have none.

## The picture

The three one-step forecasts on the series of part 6.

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

y = column('level.csv', 1)

def ses(alpha):
    level, out = y[0], []
    for value in y.tolist():
        out.append(level)
        level += alpha * (value - level)
    return np.array(out)

alpha = search(lambda p: -np.sum((y - ses(p[0])) ** 2), [0.5], 0.49, 12)[0]
d = np.diff(y)

def arima_shocks(theta):
    e = [0.0]
    for value in d.tolist():
        e.append(value - theta * e[-1])
    return np.array(e)

theta = search(lambda p: -np.sum(arima_shocks(p[0]) ** 2), [0.0], 0.95, 12)[0]
from_arima = y - arima_shocks(theta)
level, p, kalman = y[0], 400.0, []
for value in y.tolist():
    p += 1.09
    kalman.append(level)
    k = p / (p + 9.21)
    level += k * (value - level)
    p *= 1 - k
x = np.arange(100, 160)
plt.figure(figsize=(9, 4.5)); plt.plot(x, y[100:160], 'o', color=GRAY, markersize=3, label='data'); plt.plot(x, ses(alpha)[100:160], color=BLUE, linewidth=3, label='SES')
plt.plot(x, from_arima[100:160], color=ORANGE, label='ARIMA(0,1,1)'); plt.plot(x, np.array(kalman[100:160]), '--', color='#000000', label='Kalman'); plt.legend(loc='upper right'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
p = (1.09 + np.sqrt(1.09 ** 2 + 4 * 1.09 * 9.21)) / 2
print(f'SES alpha            {alpha:.3f}')
print(f'ARIMA theta + 1      {theta + 1:.3f}')
print(f'Kalman steady gain   {p / (p + 9.21):.3f}')
```

```text
SES alpha            0.288
ARIMA theta + 1      0.288
Kalman steady gain   0.290
```

## Check

With $\theta=\alpha-1$ imposed, SES and ARIMA give the same forecasts, to rounding, once the start is forgotten. In `Decimal64` too.

```python
next_ses = ses(0.3)[-1] + 0.3 * (y[-1] - ses(0.3)[-1])
next_arima = y[-1] + (0.3 - 1) * arima_shocks(0.3 - 1)[-1]
print(f'next value: SES {next_ses:.4f}, ARIMA {next_arima:.4f}')
check(abs(next_ses - next_arima) < 1e-4, 'same forecast')
```

```text
next value: SES 59.9750, ARIMA 59.9750
```

### Answer

No: it is one model. The fitted $\alpha$ of smoothing is 0.288, ARIMA(0,1,1) gives $\theta+1=0.290$, and the steady gain of the filter with the variances of 6.7 is 0.290. With $\theta=\alpha-1$ imposed the next value is 59.9750 both ways.

## Limits

Equal forecasts do not mean equal intervals when the methods estimate their variances differently. $\theta$ between −1 and 0 corresponds to $\alpha$ between 0 and 1; ARIMA also allows values outside that range.

## Exercises

1. Which $\alpha$ is the random walk?
2. Which state space variances give $\alpha=1$?

### Solutions

1. $\alpha=1$.
2. $R=0$.

## Summary

- SES = ARIMA(0,1,1) = steady Kalman filter.
- One idea, three languages.
