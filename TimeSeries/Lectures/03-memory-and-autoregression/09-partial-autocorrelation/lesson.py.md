# 3.9 Partial autocorrelation and the order

**Question.** How many past values does the model really need?

**You need:** 3.8. **You get:** how to choose p.

## The idea

The autocorrelation at lag 2 of an AR(1) is not zero: $y_t$ is linked to $y_{t-2}$ **through** $y_{t-1}$. The **partial** autocorrelation at lag $k$ removes the effect of the values in between. It is exactly the last coefficient of an AR($k$):

$$\mathrm{pacf}(k) = \kappa_k = \varphi_{kk} \tag{1}$$

So for an AR($p$) the PACF **cuts off** after lag $p$. Estimated values are noisy: compare with $\pm1.96/\sqrt n$.

A moving average process (7.1) does the opposite: its ACF cuts off and its PACF decays.

Another way to choose the order: try each and keep the one that **forecasts** best on unseen data.

## The picture

ACF and PACF of two **simulated** series: an AR(2) and a moving average MA(1).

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

def acf(v, lags):
    c = v - v.mean()
    return np.array([np.sum(c[k:] * c[:len(c) - k]) / np.sum(c * c) for k in range(lags + 1)])

def ljung_box(v, h):
    r, n = acf(v, h)[1:], len(v)
    return n * (n + 2) * np.sum(r ** 2 / (n - np.arange(1, h + 1)))

def ols(x, y):
    return np.linalg.lstsq(x, y, rcond=None)[0]

def lagged(v, p):
    return np.array([np.concatenate(([1.0], v[t - p:t][::-1])) for t in range(p, len(v))]), v[p:]

ar, ma = column('ar2.csv', 1), column('ma1.csv', 1)
lags = np.arange(1, 13)
limit = 1.96 / np.sqrt(600)

def pacf(v, h):
    r = acf(v, h)
    return np.array([np.linalg.solve(np.array([[r[abs(i - j)] for j in range(k)] for i in range(k)]), r[1:k + 1])[-1] for k in range(1, h + 1)])

plt.figure(figsize=(10, 6))
for row, (name, v) in enumerate((('AR(2)', ar), ('MA(1)', ma))):
    for col, (kind, values, color) in enumerate((('ACF', acf(v, 12)[1:], GRAY), ('PACF', pacf(v, 12), BLUE))):
        plt.subplot(2, 2, 2 * row + col + 1); plt.bar(lags, values, width=0.4, color=color); plt.plot(lags, np.full(12, limit), '--', color=ORANGE); plt.ylim(-0.6, 1); plt.title(f'{name} {kind}')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The first partial autocorrelations, and the one-step error of each order on the last 100 values.

```python
print('PACF 1..4: ' + '  '.join(f'{k:.3f}' for k in pacf(ar, 4)))
for p in (1, 2, 3, 6):
    errors = []
    for T in range(500, 600):
        past = ar[:T]
        r = acf(past, p)
        phi = np.linalg.solve(np.array([[r[abs(i - j)] for j in range(p)] for i in range(p)]), r[1:])
        errors.append(abs(ar[T] - past.mean() - phi @ (past[-p:][::-1] - past.mean())))
    print(f'AR({p}): one-step MAE {np.mean(errors):.3f}')
```

```text
PACF 1..4: 0.787  -0.440  0.015  -0.028
AR(1): one-step MAE 1.004
AR(2): one-step MAE 0.911
AR(3): one-step MAE 0.910
AR(6): one-step MAE 0.913
```

## Check

The last coefficient of an AR(3) fit is the PACF at lag 3.

```python
r = acf(ar, 3)
last = np.linalg.solve(np.array([[r[abs(i - j)] for j in range(3)] for i in range(3)]), r[1:])[-1]
print(f'{last:.4f} and {pacf(ar, 3)[2]:.4f}')
check(abs(last - pacf(ar, 3)[2]) < 1e-12, 'equation (1)')
```

```text
0.0149 and 0.0149
```

### Answer

As many as the PACF shows, checked by forecasting. It is 0.787, $-0.440$ and then near zero, and the one-step error drops from 1.004 (AR 1) to 0.911 (AR 2), with no gain after that.

## Limits

Real series rarely cut off cleanly. The plots suggest candidates; a backtest or an information criterion (7.8) chooses.

## Exercises

1. What PACF do you expect from white noise?
2. Why is AR(6) not much worse than AR(2) here?

### Solutions

1. All values inside the band.
2. The extra coefficients are estimated near zero: they add little noise with 500 points.

## Summary

- PACF at lag $k$ is the last coefficient of AR($k$).
- It cuts off at the order of an autoregression.
