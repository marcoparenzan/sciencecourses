# 10.5 Quantiles and the pinball loss

**Question.** A forecast says "9 times in 10, fewer than 4 spare parts". How is such a claim scored?

**You need:** 10.1, 2.4. **You get:** how to judge a forecast of a quantile.

## The idea

A **quantile forecast** $q_p$ claims that the outcome is below it with probability $p$. The proper score is the **pinball loss**:

$$\rho_p(y, q) = \begin{cases} p\,(y-q) & y\ge q\\ (1-p)\,(q-y) & y<q\end{cases} \tag{1}$$

With $p=0.9$, being below the outcome costs nine times as much as being above. Its average is smallest when $q$ is the true $p$-quantile: a forecaster cannot gain by lying. With $p=0.5$ it is half the absolute error.

## The picture

**Simulated** daily sales of a spare part: small counts, many zeros. And the average loss of each constant forecast for $p=0.9$.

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

def seasonal_naive(train, m, horizon):
    return np.array([train[len(train) - m + h % m] for h in range(horizon)])

def seasonal_errors(y, m, horizon, start):
    """Errors of the seasonal naive forecast from rolling origins: one row per origin, one column per horizon."""
    return np.array([y[t:t + horizon] - seasonal_naive(y[:t], m, horizon) for t in range(start, len(y) - horizon + 1)])

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def fit_ar1(y):
    X = np.array([np.ones(len(y) - 1), y[:-1]]).T
    c, phi = ols(X, y[1:])
    return c, phi, y[1:] - X @ np.array([c, phi])

def pinball(actual, q, p):
    e = actual - q
    return np.mean(np.maximum(p * e, (p - 1) * e))

y = column('demand.csv', 1)
candidates = np.arange(61) * 0.1
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.bar(np.arange(200), y, color=BLUE, width=0.8); plt.title('units per day')
plt.subplot(2, 1, 2); plt.plot(candidates, np.array([pinball(y, q, 0.9) for q in candidates]), color=ORANGE, linewidth=2); plt.title('pinball loss, p = 0.9'); plt.xlabel('forecast q')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for p in (0.5, 0.9):
    q = np.quantile(y, p)
    print(f'p = {p}: quantile {q:.1f}, loss {pinball(y, q, p):.3f}; yesterday\'s value {pinball(y[1:], y[:-1], p):.3f}')
print(f'mean of the demand {y.mean():.2f}')
```

```text
p = 0.5: quantile 2.0, loss 0.485; yesterday's value 0.628
p = 0.9: quantile 3.0, loss 0.210; yesterday's value 0.624
mean of the demand 1.60
```

## Check

The quantile beats its neighbours.

```python
best = np.quantile(y, 0.9)
check(pinball(y, best, 0.9) <= min(pinball(y, best - 0.5, 0.9), pinball(y, best + 0.5, 0.9)), 'minimum')
print(f'{pinball(y, best - 1, 0.9):.3f}  {pinball(y, best, 0.9):.3f}  {pinball(y, best + 1, 0.9):.3f}')
```

```text
0.325  0.210  0.255
```

### Answer

With the pinball loss. For $p=0.9$ the constant forecast 3 has loss 0.210, against 0.325 for 2 and 0.255 for 4; using yesterday\'s sales as the quantile costs 0.624. The median is 2 while the mean is 1.60.

## Limits

Quantiles of counts are steps, and many values tie for the minimum. A far quantile such as 0.999 cannot be verified on a few hundred days.

## Exercises

1. Which $p$ makes the pinball loss proportional to the absolute error?
2. Why not score quantiles with the squared error?

### Solutions

1. $p=0.5$.
2. The squared error is smallest at the mean, not at a quantile.

## Summary

- A quantile claim has a proper score.
- Asymmetric costs, asymmetric loss.
