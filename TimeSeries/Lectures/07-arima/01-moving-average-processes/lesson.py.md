# 7.1 Moving average processes

**Question.** A shock is felt today and tomorrow, and then never again. What does such a series look like?

**You need:** 3.2, 3.5. **You get:** memory that lasts exactly q steps.

## The idea

A **moving average process** of order $q$ is a finite mixture of the last shocks:

$$y_t = \mu + e_t + \theta_1 e_{t-1} + \dots + \theta_q e_{t-q} \tag{1}$$

Despite the name it is not the moving average of 2.2: the weights are on the **unseen shocks**, not on past values.

Two values more than $q$ steps apart share no shock, so their correlation is **exactly zero**: the ACF cuts off after lag $q$. For $q=1$

$$\rho_1 = \frac{\theta}{1+\theta^2}, \qquad \rho_k = 0 \;\; (k>1) \tag{2}$$

and $|\rho_1|$ can never exceed 0.5. The PACF, on the contrary, decays slowly. This is the mirror image of autoregression (3.6).

## The picture

**Simulated** data with $\mu=10$ and $\theta=0.8$.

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
plt.figure(figsize=(9, 8))
plt.subplot(3, 1, 1); plt.plot(np.arange(150), y[:150], color=BLUE); plt.title('an MA(1)')
correlogram((3, 1, 2), acf(y, 12), len(y), 'ACF')
correlogram((3, 1, 3), pacf(y, 12), len(y), 'PACF')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print('r1..r4 = ' + '  '.join(f'{v:.3f}' for v in acf(y, 4)[1:]))
print(f'theory: r1 = {0.8 / 1.64:.3f}, then 0')
```

```text
r1..r4 = 0.492  0.006  -0.002  0.019
theory: r1 = 0.488, then 0
```

## Check

Solve (2) backwards: which $\theta$ gives the observed $r_1$? There are two, $\theta$ and $1/\theta$.

```python
r = min(acf(y, 1)[1], 0.4999)
small = (1 - np.sqrt(1 - 4 * r * r)) / (2 * r)
large = 1 / small
print(f'theta = {small:.2f} or {large:.2f}')
check(abs(small / (1 + small * small) - large / (1 + large * large)) < 1e-9, 'same correlation')
```

```text
theta = 0.83 or 1.20
```

### Answer

The memory is visible only at lag 1: $r_1=0.492$ against a theoretical 0.488, then 0.006, −0.002, 0.019. The same in `double` and `Decimal64`. From $r_1$ alone, $\theta$ could be 0.83 or 1.20: lesson 7.3 says which to keep.

## Limits

Solving (2) is a poor estimator, above all when $r_1$ is near 0.5, where a tiny change of $r_1$ moves $\theta$ a lot. Estimation comes in 7.5 and 7.6.

## Exercises

1. What is the forecast of an MA(1) two steps ahead?
2. Why can $|\rho_1|$ not exceed 0.5?

### Solutions

1. The mean $\mu$: both shocks of the future are unknown.
2. $\theta/(1+\theta^2)$ is largest at $\theta=\pm1$, where it is 0.5.

## Summary

- MA(q): the last q shocks.
- ACF cuts off at q.
