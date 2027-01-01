# 4.3 Choosing alpha

**Question.** Which $\alpha$ should we use, and how much does it matter?

**You need:** 4.2, 2.7. **You get:** estimation by one-step errors.

## The idea

Choose the $\alpha$ that would have forecast best **one step ahead** on the past:

$$\hat\alpha = \arg\min_\alpha \sum_{t=2}^{n} \left(y_t - \ell_{t-1}(\alpha)\right)^2 \tag{1}$$

There is no formula: the sum is searched numerically. For one parameter the **golden section** search shrinks the interval by 0.618 at each step and needs only comparisons, so it works in any number type.

Each error in (1) uses only the past of its instant, so the criterion is not leaking. The chosen $\alpha$ itself, however, has seen the whole training set: judge the result on a later test set.

For this simulated series there is a theoretical answer too: the level drifts with variance $q=1$ and is seen with noise variance $r=9$, and lesson 6.4 shows that the best $\alpha$ depends on $q/r$ alone.

## The picture

The one-step error as a function of $\alpha$.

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

def ses(y, alpha):
    level, fitted = y[0], np.array(y, dtype=float)
    for t in range(1, len(y)):
        fitted[t] = level
        level = level + alpha * (y[t] - level)
    return fitted, level

def holt(y, alpha, beta, phi=1.0):
    level, slope = y[0], y[1] - y[0]
    fitted = np.array(y, dtype=float)
    for t in range(1, len(y)):
        fitted[t] = level + phi * slope
        previous = level
        level = fitted[t] + alpha * (y[t] - fitted[t])
        slope = beta * (level - previous) + (1 - beta) * phi * slope
    return fitted, level, slope

def holt_path(level, slope, h, phi=1.0):
    return level + slope * np.cumsum(phi ** np.arange(1, h + 1))

def holt_winters(y, m, alpha, beta, gamma, h, multiplicative=False):
    first = y[:m].mean()
    slope = (y[m:2 * m].mean() - first) / m
    level = first + slope * (m - 1) / 2
    base = first + slope * (np.arange(m) - (m - 1) / 2)
    season = y[:m] / base if multiplicative else y[:m] - base
    fitted = np.array(y, dtype=float)
    for t in range(m, len(y)):
        s, expected = season[t % m], level + slope
        fitted[t] = expected * s if multiplicative else expected + s
        previous = level
        level = alpha * (y[t] / s if multiplicative else y[t] - s) + (1 - alpha) * expected
        slope = beta * (level - previous) + (1 - beta) * slope
        season[t % m] = gamma * (y[t] / expected if multiplicative else y[t] - expected) + (1 - gamma) * s
    steps = np.arange(1, h + 1)
    pattern = season[(len(y) + steps - 1) % m]
    forecast = (level + steps * slope) * pattern if multiplicative else level + steps * slope + pattern
    return fitted, forecast

y = column('level.csv', 1)

def score(a, v=y):
    return np.sum((v[1:] - ses(v, a)[0][1:]) ** 2)

alphas = np.arange(1, 100) / 100
rmse = np.array([np.sqrt(score(a) / (len(y) - 1)) for a in alphas])
plt.figure(figsize=(9, 4.2)); plt.plot(alphas, rmse, color=BLUE, linewidth=2); plt.xlabel('alpha'); plt.ylabel('one-step RMSE')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
def golden(f, lo=0.0, hi=1.0):
    r = (5 ** 0.5 - 1) / 2
    while hi - lo > 1e-7:
        a, b = hi - r * (hi - lo), lo + r * (hi - lo)
        if f(a) < f(b):
            hi = b
        else:
            lo = a
    return (lo + hi) / 2

best = golden(score)
print(f'alpha = {best:.4f}')
train = golden(lambda a: score(a, y[:200]))

def later(a):
    return np.sqrt(np.mean([(y[t] - ses(y[:t], a)[1]) ** 2 for t in range(200, 300)]))

print(f'chosen on the first 200: {train:.3f}; RMSE on the last 100: {later(train):.3f}, with alpha 0.8: {later(0.8):.3f}')
```

```text
alpha = 0.2877
chosen on the first 200: 0.335; RMSE on the last 100: 3.877, with alpha 0.8: 4.283
```

## Check

The theoretical value for $q/r = 1/9$: $P = (q+\sqrt{q^2+4qr})/2$, $\alpha = P/(P+r)$.

```python
p = (1 + np.sqrt(1 + 4 * 9)) / 2
theory = p / (p + 9)
print(f'theory {theory:.3f}, estimated {best:.3f}')
check(abs(theory - best) < 0.1, 'close to theory')
```

```text
theory 0.282, estimated 0.288
```

### Answer

The one with the smallest one-step error: 0.288, next to the theoretical 0.282. Chosen on the first 200 values (0.335) it still gives RMSE 3.88 on the last 100, against 4.28 for a careless 0.8.

## Limits

The curve is flat near its minimum: very different values forecast almost equally well. An estimate near 0 or 1 is a hint that this is the wrong model.

## Exercises

1. Why not choose $\alpha$ by the errors on the test set?
2. What does $\hat\alpha\approx1$ say about the series?

### Solutions

1. The test would then have been used to choose, and its score would be optimistic (2.8).
2. The series behaves like a random walk: the last value is the best level.

## Summary

- Estimate $\alpha$ from one-step errors.
- Flat minima: the exact value matters little.
