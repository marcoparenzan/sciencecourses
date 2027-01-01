# 7.2 ARMA models

**Question.** Neither the ACF nor the PACF cuts off. What then?

**You need:** 7.1, 3.5. **You get:** both kinds of memory in few parameters.

## The idea

Put autoregression and moving average together, **ARMA(p,q)**:

$$y_t = c + \sum_{i=1}^p \phi_i y_{t-i} + e_t + \sum_{j=1}^q \theta_j e_{t-j} \tag{1}$$

The point is **parsimony**: a pattern that would need a long AR or a long MA is often described by one coefficient of each. For ARMA(1,1) the ACF jumps to $\rho_1$ and then decays as $\rho_k = \phi\,\rho_{k-1}$; both ACF and PACF **tail off**.

| Model | ACF | PACF |
|---|---|---|
| AR(p) | tails off | cuts off at p |
| MA(q) | cuts off at q | tails off |
| ARMA(p,q) | tails off | tails off |

## The picture

**Simulated** data: $c=3$, $\phi=0.7$, $\theta=0.5$.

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
plt.figure(figsize=(9, 8))
plt.subplot(3, 1, 1); plt.plot(np.arange(200), y[:200], color=BLUE); plt.title('an ARMA(1,1)')
correlogram((3, 1, 2), acf(y, 12), len(y), 'ACF')
correlogram((3, 1, 3), pacf(y, 12), len(y), 'PACF')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

After lag 1 the ratio $r_k/r_{k-1}$ estimates $\phi$, and the mean is $c/(1-\phi)$.

```python
r = acf(y, 5)
for k in range(1, 6):
    print(f'r{k} = {r[k]:.3f}' + (f'   ratio {r[k] / r[k - 1]:.2f}' if k > 1 else ''))
print(f'mean {y.mean():.2f}, theory {3 / 0.3:.2f}')
```

```text
r1 = 0.826
r2 = 0.567   ratio 0.69
r3 = 0.388   ratio 0.68
r4 = 0.266   ratio 0.68
r5 = 0.196   ratio 0.74
mean 10.14, theory 10.00
```

## Check

The theoretical value $\rho_1 = \dfrac{(1+\phi\theta)(\phi+\theta)}{1+2\phi\theta+\theta^2}$.

```python
rho1 = 1.35 * 1.2 / 1.95
print(f'theory {rho1:.3f}, data {r[1]:.3f}')
check(abs(rho1 - r[1]) < 0.07, 'matches the recipe')
```

```text
theory 0.831, data 0.826
```

### Answer

Combine both. The correlations decay with an almost constant ratio, 0.69, 0.68, 0.68, which estimates $\phi=0.7$; the first one, 0.826, is higher than $\phi$ because of $\theta$, as theory says (0.831). The mean is 10.14 against $c/(1-\phi)=10$.

## Limits

The table helps to guess the type, not the exact orders: sample correlations are noisy, and two different ARMA models can look alike. A common factor on both sides cancels and makes the parameters undetermined.

## Exercises

1. What is ARMA(1,1) with $\theta=-\phi$?
2. Which model is $y_t = 0.5y_{t-1}+e_t-0.5e_{t-1}$?

### Solutions

1. White noise around the mean: the factors cancel.
2. White noise again.

## Summary

- AR and MA together.
- Few parameters, both correlograms tail off.
