# 8.3 GARCH

**Question.** Clusters last weeks. Must the model have weeks of lags?

**You need:** 8.2. **You get:** long memory of volatility with three numbers.

## The idea

Bollerslev (1986) adds the previous variance:

$$\sigma_t^2 = \omega + \alpha\, e_{t-1}^2 + \beta\, \sigma_{t-1}^2 \tag{1}$$

**GARCH(1,1)**. $\alpha$ is the reaction to news, $\beta$ the inertia. Unrolling (1) shows an ARCH with infinitely many lags and weights $\alpha\beta^k$: exponential smoothing of the squared shocks, with a floor.

The **persistence** $\alpha+\beta$ must be below 1 for a finite long run variance $\omega/(1-\alpha-\beta)$. Parameters come from maximum likelihood; **variance targeting** sets $\omega = s^2(1-\alpha-\beta)$ and leaves two numbers to search.

## The picture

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

y = column('returns.csv', 1)
omega, alpha, beta = fit_garch(y)
sigma = np.sqrt(variances(y, omega, alpha, beta))
plt.figure(figsize=(9, 4.5)); plt.plot(np.arange(1500), np.abs(y), color=GRAY, linewidth=0.6, label='|change|'); plt.plot(np.arange(1500), sigma, color=BLUE, linewidth=1.8, label='sigma'); plt.legend(loc='upper left'); plt.xlabel('day')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print(f'omega = {omega:.3f}, alpha = {alpha:.3f}, beta = {beta:.3f}  (recipe 0.050, 0.100, 0.850)')
print(f'persistence {alpha + beta:.3f}, long run sd {np.sqrt(omega / (1 - alpha - beta)):.3f}')
print(f'log-likelihood {garch_loglik(y, omega, alpha, beta):.2f}')
```

```text
omega = 0.071, alpha = 0.084, beta = 0.837  (recipe 0.050, 0.100, 0.850)
persistence 0.921, long run sd 0.945
log-likelihood -2018.45
```

## Check

Divide each change by its $\sigma_t$: what is left should have no clustering.

```python
z = y / sigma
r, n = acf(z * z, 20), len(z)
q = n * (n + 2) * sum(r[k] ** 2 / (n - k) for k in range(1, 21))
print(f'standardised: variance {np.mean(z * z):.2f}, Ljung-Box Q of squares {q:.1f} (5 % limit 28.9)')
check(q < 34.8, 'clustering explained')
```

```text
standardised: variance 1.00, Ljung-Box Q of squares 24.0 (5 % limit 28.9)
```

### Answer

No: one lag of the variance is enough. The fit gives $\alpha=0.083$, $\beta=0.837$, persistence 0.92 (recipe 0.95), with 1500 points: the parameters are only roughly right. After dividing by $\sigma_t$ the squares show no significant memory.

## Limits

Good and bad surprises count the same, which for prices is often untrue (asymmetric versions exist). The parameters are estimated poorly on short series: a few hundred points are not enough.

## Exercises

1. What are the weights of past squared shocks?
2. What happens when $\alpha+\beta=1$?

### Solutions

1. $\alpha\beta^{k-1}$ for the shock $k$ days back.
2. No finite long run variance; shocks to the variance never fade (integrated GARCH).

## Summary

- Reaction $\alpha$, inertia $\beta$.
- Three numbers, long memory.
