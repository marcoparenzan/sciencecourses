# 8.2 ARCH: variance that reacts

**Question.** How can a model say that a large shock today makes tomorrow more uncertain?

**You need:** 8.1. **You get:** the first model of a changing variance.

## The idea

Engle (1982). Let the variance be a function of the last shock:

$$e_t = \sigma_t z_t, \qquad \sigma_t^2 = \omega + \alpha\, e_{t-1}^2, \qquad z_t\sim N(0,1) \tag{1}$$

This is **ARCH(1)**. The shocks stay uncorrelated, but their squares follow an autoregression. The long run variance is $\omega/(1-\alpha)$.

A side effect matters: mixing normal variables with different variances gives **fat tails**. The kurtosis is $3(1-\alpha^2)/(1-3\alpha^2)$, above the normal value 3: extreme days are more frequent than a normal distribution would predict.

## The picture

**Simulated** ARCH(1) with $\omega=0.5$, $\alpha=0.5$: today's square against yesterday's shock.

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

e = column('arch.csv', 1)
grid = -4 + np.arange(81) * 0.1
plt.figure(figsize=(7, 4.8)); plt.plot(e[:-1], e[1:] ** 2, 'o', color=BLUE, markersize=3)
plt.plot(grid, 0.5 + 0.5 * grid ** 2, color=ORANGE, linewidth=2, label='sigma squared'); plt.ylim(0, 16); plt.legend(loc='upper center'); plt.xlabel('shock yesterday'); plt.ylabel('square today')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

ARCH(1) is GARCH(1,1) with $\beta=0$. Estimate $\alpha$ by likelihood, with $\omega$ tied to the sample variance.

```python
s2 = np.mean(e * e)
alphas = np.arange(1, 100) / 100
ll = garch_loglik(e, s2 * (1 - alphas), alphas, 0 * alphas)
alpha = alphas[np.argmax(ll)]
print(f'alpha = {alpha:.2f}, omega = {s2 * (1 - alpha):.3f}')
```

```text
alpha = 0.55, omega = 0.542
```

## Check

Fat tails: count the days beyond three standard deviations. A normal variable does it 0.27 % of the time.

```python
variance = np.mean(e * e)
kurtosis = np.mean(e ** 4) / variance ** 2
beyond = np.mean(np.abs(e) > 3 * np.sqrt(variance))
print(f'kurtosis {kurtosis:.1f} (normal 3), beyond 3 sd {100 * beyond:.2f} %')
check(kurtosis > 3.5 and beyond > 0.0027, 'fat tails')
```

```text
kurtosis 10.6 (normal 3), beyond 3 sd 1.27 %
```

### Answer

Make the variance a function of yesterday\'s squared shock. Likelihood gives $\alpha=0.55$ (recipe 0.5), the same in three numeric types. The data have a kurtosis of 10.6 and 1.27 % of days beyond three standard deviations, about five times what a normal variable would give.

## Limits

ARCH(1) forgets after one step; real clusters last longer and need many lags, or 8.3. The sample kurtosis of heavy tailed data is very unstable.

## Exercises

1. What does $\alpha=0$ give?
2. Why must $\omega$ be positive and $\alpha$ non negative?

### Solutions

1. Constant variance: ordinary white noise.
2. To keep the variance positive whatever the past.

## Summary

- Variance depends on the last shock.
- Uncorrelated shocks, fat tails.
