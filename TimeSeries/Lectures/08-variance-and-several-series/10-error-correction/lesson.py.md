# 8.10 Error correction

**Question.** Once two series are tied, how does the tie help to forecast them?

**You need:** 8.9, 8.8. **You get:** a model that forecasts the changes and pulls back to the line.

## The idea

If $y$ and $x$ are cointegrated, there is a model for the **changes** that remembers the level (the representation theorem of Engle and Granger):

$$\Delta y_t = c + \alpha\,\underbrace{(y_{t-1} - a - b\,x_{t-1})}_{u_{t-1}} + \gamma\,\Delta x_t + e_t \tag{1}$$

$\alpha<0$ is the **speed of adjustment**: the share of yesterday's gap closed today. A gap of $u$ shrinks by half in about $\ln 0.5 / \ln(1+\alpha)$ steps.

A model in differences alone (8.6) drops the term $\alpha u_{t-1}$ and lets the two series drift apart in its forecasts.

## The picture

The gap of today against the change of $y$ tomorrow.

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

def ols(X, y):
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ beta
    errors = np.sqrt(e @ e / (len(y) - X.shape[1]) * np.diag(np.linalg.inv(X.T @ X)))
    return beta, errors, e

def adf(y):
    """The augmented Dickey-Fuller statistic with a constant and floor((n - 1)^(1/3)) lagged differences."""
    k = int(np.floor((len(y) - 1) ** (1 / 3) + 1e-9))
    d = np.diff(y)
    X = np.array([[1.0, y[t]] + [d[t - i] for i in range(1, k + 1)] for t in range(k, len(d))])
    beta, errors, e = ols(X, d[k:])
    return beta[1] / errors[1]

x, y = column('pair.csv', 1), column('pair.csv', 2)
beta, _, u = ols(np.array([np.ones(len(x)), x]).T, y)
plt.figure(figsize=(6, 5)); plt.plot(u[:-1], np.diff(y), '.', color=BLUE); plt.xlabel('gap yesterday'); plt.ylabel('change of y today')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
dx, dy = np.diff(x), np.diff(y)
c, alpha, gamma = ols(np.array([np.ones(len(dy)), u[:-1], dx]).T, dy)[0]
print(f'adjustment {alpha:.3f}, short run {gamma:.3f}, half life {np.log(0.5) / np.log(1 + alpha):.1f} steps')
```

```text
adjustment -0.199, short run 0.813, half life 3.1 steps
```

## Check

The value of the tie: forecast $y$ 20 steps ahead, knowing the future of $x$, from every origin after 300. Estimates from the first 300 values only.

```python
beta, _, u300 = ols(np.array([np.ones(300), x[:300]]).T, y[:300])
c, alpha, gamma = ols(np.array([np.ones(299), u300[:-1], np.diff(x[:300])]).T, np.diff(y[:300]))[0]
plain = ols(np.array([np.ones(299), np.diff(x[:300])]).T, np.diff(y[:300]))[0]
with_, without, origins = 0.0, 0.0, 0
for s in range(300, len(y) - 19):
    a = b = y[s - 1]
    for t in range(s, s + 20):
        gap = a - beta[0] - beta[1] * x[t - 1]
        a += c + alpha * gap + gamma * (x[t] - x[t - 1])
        b += plain[0] + plain[1] * (x[t] - x[t - 1])
    with_ += (y[s + 19] - a) ** 2
    without += (y[s + 19] - b) ** 2
    origins += 1
print(f'20 steps ahead, RMSE: with the gap {np.sqrt(with_ / origins):.2f}, differences only {np.sqrt(without / origins):.2f}')
check(with_ < without, 'the tie helps')
```

```text
20 steps ahead, RMSE: with the gap 1.86, differences only 2.22
```

### Answer

Through the gap. Each step closes 20 % of yesterday's distance from the line ($\alpha = -0.199$), so half of a gap is gone in about 3 steps. Twenty steps ahead the model with the gap errs by 1.86, the model of the differences alone by 2.22: the second forgets where the line is.

## Limits

Here the future of $x$ was given. In real use it must be forecast too, with a second equation (a vector error correction model). A tie that held in the past can break: watch the gap (9).

## Exercises

1. What does $\alpha = 0$ mean?
2. And $\alpha = -1$?

### Solutions

1. Gaps are never closed: the series are not cointegrated.
2. The whole gap is closed in one step.

## Summary

- Model the changes, plus a pull towards the long-run line.
- The speed of adjustment has a half life.
