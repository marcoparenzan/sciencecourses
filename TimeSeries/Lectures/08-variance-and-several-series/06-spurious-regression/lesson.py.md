# 8.6 Spurious regression

**Question.** The regression has a high $R^2$. Should we believe it?

**You need:** 8.5, 3.4, 2.4. **You get:** how to tell a real link from two wanderings.

## The idea

Granger and Newbold (1974): regress one random walk on another, **independent** one, and the usual output often shows a strong, "significant" link. Both wander, and wandering things agree by chance over long stretches.

The clue is in the **residuals**: they wander too. Ordinary regression theory assumes they do not, so its $R^2$ and tests mean nothing.

Two remedies. Regress the **differences**. Or check for **cointegration** (Engle and Granger, 1987): if some combination $y_t - a - b x_t$ is stationary, the two series really are tied, and their levels may be regressed.

## The picture

**Simulated**: $a$ and $b$ are independent; $c$ is built from $a$.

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

a, b, c = column('walks.csv', 1), column('walks.csv', 2), column('walks.csv', 3)

def line(x, y):
    X = np.array([np.ones(len(x)), x]).T
    intercept, slope = ols(X, y)
    e = y - intercept - slope * x
    return intercept, slope, e, 1 - np.sum(e * e) / np.sum((y - y.mean()) ** 2)

false_, true_ = line(a, b), line(a, c)
t = np.arange(300)
plt.figure(figsize=(9, 7))
plt.subplot(3, 1, 1); plt.plot(t, a, color=BLUE, label='a'); plt.plot(t, b, color=ORANGE, label='b'); plt.plot(t, c, color=GREEN, label='c'); plt.legend(loc='upper left')
plt.subplot(3, 1, 2); plt.plot(t, false_[2], color=ORANGE); plt.title('residuals of b on a')
plt.subplot(3, 1, 3); plt.plot(t, true_[2], color=GREEN); plt.title('residuals of c on a')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, fit, y in (('b on a (unrelated)', false_, b), ('c on a (tied)', true_, c)):
    differences = line(np.diff(a), np.diff(y))
    print(f'{name:<20} levels: slope {fit[1]:6.2f}, R2 {fit[3]:.2f}, r1 of residuals {acf(fit[2], 1)[1]:.2f}; differences: R2 {differences[3]:.3f}')
```

```text
b on a (unrelated)   levels: slope   1.26, R2 0.36, r1 of residuals 0.97; differences: R2 0.000
c on a (tied)        levels: slope   0.53, R2 0.89, r1 of residuals 0.01; differences: R2 0.181
```

## Check

How often do unrelated walks reach an $R^2$ above 0.3? And unrelated white noises?

```python
rng = np.random.default_rng(4)
walks, noises = 0, 0
for run in range(500):
    u, v = rng.normal(size=300), rng.normal(size=300)
    walks += np.corrcoef(np.cumsum(u), np.cumsum(v))[0, 1] ** 2 > 0.3
    noises += np.corrcoef(u, v)[0, 1] ** 2 > 0.3
print(f'R2 above 0.3 in 500 pairs: random walks {100 * walks / 500:.0f} %, white noises {100 * noises / 500:.0f} %')
check(walks > 50 and noises == 0, 'spurious regression is common')
```

```text
R2 above 0.3 in 500 pairs: random walks 35 %, white noises 0 %
```

### Answer

Not by itself. The unrelated walks reach $R^2=0.36$, with residuals correlated 0.97 and an ADF statistic of only −2.34; in differences the link vanishes. The tied pair has white residuals (ADF −5.83) and keeps a link in differences. About a third of unrelated pairs of walks exceed $R^2=0.3$; white noises never do.

## Limits

The ADF limits printed in 3.4 are not the right ones for residuals of a fitted regression: Engle and Granger give stricter ones (about −3.34 at 5 % for two series). Differencing throws away the long run link when there is one.

## Exercises

1. Why are two series with a trend always correlated?
2. Give an example of a cointegrated pair.

### Solutions

1. Both are correlated with time.
2. Prices of the same good in two nearby markets, or the level of a tank measured by two drifting-free sensors.

## Summary

- Wandering series correlate by chance.
- Look at the residuals; difference or test cointegration.
