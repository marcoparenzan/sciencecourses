# 8.1 Variance that changes

**Question.** The values cannot be predicted at all. Is there really nothing to forecast?

**You need:** 3.5, 1.5. **You get:** how to see volatility clustering.

## The idea

Some series have no memory in their **values** and a strong memory in their **size**: calm periods and agitated periods follow one another. Daily price changes are the classic case; vibration, network traffic and wind can behave the same way.

Formally $E[y_t\mid\text{past}] = 0$ but

$$\sigma_t^2 = \mathrm{Var}(y_t \mid \text{past}) \tag{1}$$

changes with $t$. The signature: the ACF of $y_t$ is flat, the ACF of $y_t^2$ is not. White noise means uncorrelated, **not independent**.

A point forecast is useless here. A forecast of the **spread** is not: it says how large the risk is tomorrow.

## The picture

**Simulated** daily changes in percent, and the correlations of the values and of their squares.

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
square = y * y
plt.figure(figsize=(9, 8))
plt.subplot(3, 1, 1); plt.plot(np.arange(1500), y, color=BLUE, linewidth=0.7); plt.title('daily change, %')
correlogram((3, 1, 2), acf(y, 20), len(y), 'ACF of the values')
correlogram((3, 1, 3), acf(square, 20), len(y), 'ACF of the squares')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Ljung-Box on both, and the standard deviation in windows of 100 days.

```python
def ljung_box(v, lags=20):
    r, n = acf(v, lags), len(v)
    return n * (n + 2) * sum(r[k] ** 2 / (n - k) for k in range(1, lags + 1))

print(f'Ljung-Box Q, 20 lags (5 % limit 31.4): values {ljung_box(y):.1f}, squares {ljung_box(square):.1f}')
sd = np.array([np.sqrt(np.mean(y[i * 100:i * 100 + 100] ** 2)) for i in range(15)])
print(f'standard deviation by 100 days: smallest {sd.min():.2f}, largest {sd.max():.2f}')
```

```text
Ljung-Box Q, 20 lags (5 % limit 31.4): values 22.5, squares 104.0
standard deviation by 100 days: smallest 0.76, largest 1.22
```

## Check

Shuffle the days: the distribution is the same, the clustering is gone.

```python
shuffled = y[np.random.default_rng(3).permutation(len(y))]
before, after = acf(square, 1)[1], acf(shuffled ** 2, 1)[1]
print(f'lag-1 correlation of squares: {before:.3f} in order, {after:.3f} shuffled')
check(before > 0.08 and abs(after) < 0.08, 'order matters')
```

```text
lag-1 correlation of squares: 0.096 in order, 0.001 shuffled
```

### Answer

The size can be forecast. The values pass Ljung-Box ($p=0.31$), their squares fail it completely ($p\approx10^{-13}$), and the standard deviation in blocks of 100 days ranges from 0.76 to 1.22. Shuffling the days removes the correlation of the squares.

## Limits

A single jump in level also produces autocorrelated squares. Look at the plot and remove trends and seasons from the mean first.

## Exercises

1. Are uncorrelated values necessarily independent?
2. Why look at squares and not at the values?

### Solutions

1. No: these squares are correlated although the values are not.
2. The sign is unpredictable and cancels; the square keeps the size.

## Summary

- Volatility clusters.
- Flat ACF of values, visible ACF of squares.
