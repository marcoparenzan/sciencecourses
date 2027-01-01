# 8.5 Cross-correlation: who comes first

**Question.** Two series move together. Does one announce the other?

**You need:** 1.5, 3.5, 7.7. **You get:** finding a delay between two series.

## The idea

Correlate $x_t$ with $y_{t+k}$ for every shift $k$:

$$r_{xy}(k) = \mathrm{corr}(x_t,\, y_{t+k}) \tag{1}$$

A peak at $k>0$ says $x$ **leads** $y$ by $k$ steps: useful, since $x_t$ can then forecast $y_{t+k}$.

One trap. If both series have strong memory of their own, the peak is broad and neighbouring lags look significant too. **Prewhitening** removes this: fit an AR to $x$, apply the same filter to both, and correlate what is left. A true delay then stands out as a single spike.

## The picture

**Simulated**: $y$ follows $x$ four steps later.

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

x, y = column('leadlag.csv', 1), column('leadlag.csv', 2)
lags = np.arange(-12, 13)

def cross(a, b, maximum=12):
    n = len(a)
    return np.array([np.corrcoef(a[max(-k, 0):n - max(k, 0)], b[max(k, 0):n - max(-k, 0)])[0, 1] for k in range(-maximum, maximum + 1)])

raw = cross(x, y)
phi = acf(x, 1)[1]
white = cross(x[1:] - phi * x[:-1], y[1:] - phi * y[:-1])
plt.figure(figsize=(9, 7))
plt.subplot(3, 1, 1); plt.plot(np.arange(100), x[:100], color=BLUE, label='x'); plt.plot(np.arange(100), y[:100], color=ORANGE, label='y'); plt.legend(loc='upper right')
plt.subplot(3, 1, 2); plt.bar(lags, raw, color=BLUE, width=0.6); plt.title('cross-correlation')
plt.subplot(3, 1, 3); plt.bar(lags, white, color=ORANGE, width=0.6); plt.title('after prewhitening'); plt.xlabel('k')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, r in (('raw', raw), ('prewhitened', white)):
    i = np.argmax(r)
    print(f'{name}: peak at k = {lags[i]} ({r[i]:.3f}); neighbours {r[i - 1]:.3f} and {r[i + 1]:.3f}')
```

```text
raw: peak at k = 4 (0.808); neighbours 0.648 and 0.679
prewhitened: peak at k = 4 (0.537); neighbours -0.027 and 0.004
```

## Check

Use the delay to forecast: $y_{t} \approx b\,x_{t-4}$, against the last value of $y$.

```python
b = np.sum(x[:296] * y[4:300]) / np.sum(x[:296] ** 2)
lead = np.sqrt(np.mean((y[300:] - b * x[296:396]) ** 2))
naive = np.sqrt(np.mean((y[300:] - y[296:396]) ** 2))
print(f'b = {b:.2f}; four steps ahead: RMSE with the leading series {lead:.2f}, last value of y {naive:.2f}')
check(lead < naive, 'the leading series helps')
```

```text
b = 0.80; four steps ahead: RMSE with the leading series 1.08, last value of y 2.01
```

### Answer

Yes, by four steps. The raw peak is 0.81 with high neighbours (0.65, 0.68); after prewhitening it is a single spike of 0.54 with nothing beside it. Using $x_{t-4}$ the four step error is 1.08, against 2.01 with the last value of $y$.

## Limits

Leading is not causing: a third variable can drive both with different delays. Trends must be removed first (8.6). With many lags tried, some peak appears by chance.

## Exercises

1. What does a peak at $k=-3$ mean?
2. Why does the autocorrelation of $x$ widen the peak?

### Solutions

1. $y$ leads $x$ by three steps.
2. Neighbouring values of $x$ are alike, so neighbouring shifts correlate almost as well.

## Summary

- The lag of the peak is the delay.
- Prewhiten before reading it.
