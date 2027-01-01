# 7.6 Maximum likelihood

**Question.** Among all pairs $(\phi,\theta)$, which makes the observed series most probable?

**You need:** 7.5, 6.7. **You get:** the standard estimate of an ARMA.

## The idea

An ARMA is a state space model (6.1). The Kalman filter therefore gives, for any coefficients, the one-step errors $v_t$ and their variances, and with them the **exact Gaussian likelihood**, formula (1) of 6.7. Maximise it over $\phi$ and $\theta$.

There is no closed solution: a numerical search is needed. The library uses the **Nelder-Mead** simplex, restricted to the stationary and invertible region, and reports

$$\mathrm{AIC} = 2k - 2\ln L \tag{1}$$

with $k$ the number of parameters (noise variance included). The mean is a parameter when $d=0$.

## The picture

The log-likelihood surface seen along two cuts, through the true values.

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
grid = -0.9 + np.arange(37) * 0.05
plt.figure(figsize=(9, 4.2))
plt.subplot(1, 2, 1); plt.plot(grid, np.array([loglik11(centred, p, 0.5)[0] for p in grid]), color=BLUE, linewidth=2); plt.title('along phi (theta = 0.5)'); plt.xlabel('phi')
plt.subplot(1, 2, 2); plt.plot(grid, np.array([loglik11(centred, 0.7, q)[0] for q in grid]), color=ORANGE, linewidth=2); plt.title('along theta (phi = 0.7)'); plt.xlabel('theta')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for n in (600, 100):
    part = y[:n] - y[:n].mean()
    phi, theta = search(lambda p: loglik11(part, p[0], p[1])[0], [0.0, 0.0], 0.95)
    hr = hannan_rissanen(y[:n], 1, 1)
    aic = 2 * 4 - 2 * loglik11(part, phi, theta)[0]
    print(f'n = {n}: likelihood phi {phi:.3f}, theta {theta:.3f} (AIC {aic:.1f}); Hannan-Rissanen phi {hr[1]:.3f}, theta {hr[2]:.3f}')
```

```text
n = 600: likelihood phi 0.683, theta 0.549 (AIC 1739.2); Hannan-Rissanen phi 0.702, theta 0.519
n = 100: likelihood phi 0.460, theta 0.750 (AIC 284.1); Hannan-Rissanen phi 0.600, theta 0.613
```

## Check

How variable are the two estimators? Forty fresh **simulated** series of 100 values each.

```python
rng = np.random.default_rng(5)
ml, quick = [], []
for run in range(40):
    s = simulate([0.7], [0.5], rng.normal(size=300))[200:]
    c = s - s.mean()
    ml.append(search(lambda p: loglik11(c, p[0], p[1])[0], [0.0, 0.0], 0.95, 6)[1])
    quick.append(hannan_rissanen(s, 1, 1, 10)[2])

def rmse(v):
    return np.sqrt(np.mean((np.array(v) - 0.5) ** 2))

print(f'root mean square error of theta: likelihood {rmse(ml):.3f}, Hannan-Rissanen {rmse(quick):.3f}')
check(rmse(ml) < 0.2 and rmse(quick) < 0.2, 'both estimators are usable')
```

```text
root mean square error of theta: likelihood 0.096, Hannan-Rissanen 0.111
```

### Answer

The pair with the largest likelihood: on 600 values $\phi=0.682$, $\theta=0.547$. On the first 100 values the two methods disagree more (0.46/0.75 against 0.60/0.61, recipe 0.7/0.5). In the experiment with 40 series of 100 values the errors of $\theta$ were about equal: 0.103 for likelihood and 0.095 for Hannan-Rissanen in C# (0.096 and 0.111 on the Python series). The superiority of maximum likelihood is a large-sample result; 40 short series do not show it.

## Limits

A numerical search can stop at a local maximum; compare with a second starting point when in doubt. Gaussian errors are assumed, though the estimate stays reasonable for moderately non-normal ones.

## Exercises

1. Why can the noise variance be left out of the search?
2. Why restrict the search to invertible models?

### Solutions

1. For given $\phi,\theta$ it has a closed form, the average of $v_t^2/S_t$.
2. The other solutions have the same likelihood (7.1) and could not be told apart.

## Summary

- Kalman filter gives the exact likelihood.
- Search it; best in large samples, not always in small ones.
