# 7.3 Stationarity and invertibility

**Question.** Which coefficients make sense, and why do two different $\theta$ give the same data?

**You need:** 7.2, 3.4. **You get:** the two conditions on the coefficients.

## The idea

Write (1) of 7.2 with the backshift $B$ (3.3): $\phi(B)y_t = c + \theta(B)e_t$.

- **Stationary**: all roots of $\phi(z)=1-\phi_1z-\dots$ lie **outside** the unit circle. Then $y_t = \mu + \sum_j \psi_j e_{t-j}$ with $\sum|\psi_j|<\infty$: old shocks fade.
- **Invertible**: all roots of $\theta(z) = 1+\theta_1 z+\dots$ lie outside the unit circle. Then the shock can be recovered from the past: $e_t = \sum_j \pi_j (y_{t-j}-\mu)$ with weights that fade.

An MA(1) with $\theta$ and one with $1/\theta$ have the same autocorrelations (7.1). Only the invertible one lets us compute today's shock from what we have seen, so that is the one we keep.

## The picture

Recover the shocks from the data with $e_t = y_t-\mu-\theta e_{t-1}$, starting from the wrong value $e_0=0$. With $\theta=0.8$ and with $1/\theta=1.25$.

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

y = column('ma1.csv', 1)

def shocks(theta, n=60):
    e = np.zeros(n)
    for t in range(1, n):
        e[t] = y[t] - 10 - theta * e[t - 1]
    return e

plt.figure(figsize=(9, 5))
plt.subplot(2, 1, 1); plt.plot(np.arange(60), shocks(0.8), color=BLUE); plt.title('theta = 0.8: invertible')
plt.subplot(2, 1, 2); plt.plot(np.arange(60), shocks(1.25), color=ORANGE); plt.title('theta = 1.25: the error of the start explodes'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The library tests the conditions without computing roots (the step-down of Levinson).

```python
def stationary(phi):
    return bool(np.all(np.abs(np.roots(np.concatenate([[1.0], -np.array(phi)]))) < 1 - 1e-12))

for phi in ((1.2, -0.5), (0.5, 0.6), (0.5, 0.5)):
    print(f'phi = {phi}: stationary {stationary(phi)}')
print(f'last shock recovered with 0.8: {shocks(0.8)[-1]:.2f}; with 1.25: {shocks(1.25)[-1]:.1e}')
```

```text
phi = (1.2, -0.5): stationary True
phi = (0.5, 0.6): stationary False
phi = (0.5, 0.5): stationary False
last shock recovered with 0.8: 1.29; with 1.25: -1.8e+05
```

## Check

For ARMA(1,1) the weights are $\psi_j = (\phi+\theta)\phi^{j-1}$. Compare with the response to one unit shock.

```python
impulse = np.zeros(10)
impulse[0] = 1
response = simulate([0.7], [0.5], impulse)
check(np.allclose(response[1:], 1.2 * 0.7 ** np.arange(9)), 'psi weights')
print('  '.join(f'{v:.3f}' for v in response[:6]))
```

```text
1.000  1.200  0.840  0.588  0.412  0.288
```

### Answer

Stationary: old shocks fade. Invertible: shocks can be computed from the past. Starting from a wrong $e_0$, after 59 steps $\theta=0.8$ has forgotten the mistake (last shock 1.29), while $1.25$ has multiplied it into $-1.8\cdot10^5$.

## Limits

A root near the circle is legal but troublesome: estimates become unstable and forecasts revert very slowly. A root of $\theta(z)$ on the circle often means the series was differenced once too many.

## Exercises

1. Is $\phi=1$ stationary?
2. Difference white noise once: which MA results, and is it invertible?

### Solutions

1. No: its root is on the circle, it is the random walk.
2. $e_t-e_{t-1}$, an MA(1) with $\theta=-1$: not invertible.

## Summary

- Stationary: old shocks fade.
- Invertible: shocks can be recovered.
