# 1.7 What a forecast is

**Question.** If one number must stand for an uncertain future, which number?

**You need:** mean, median, quantile. **You get:** loss functions and the forecast each one asks for.

## The idea

The future value $Y$ is a random variable. The complete forecast is its **distribution**, given what is known. A single number $f$, a **point forecast**, summarises it, and the right summary depends on what an error costs: the **loss** $L(Y - f)$. The best forecast minimises the expected loss.

- Squared error, $L(e)=e^2$. Differentiating, $\frac{d}{df}\mathrm E[(Y-f)^2] = -2(\mathrm E[Y]-f) = 0$: the best $f$ is the **mean**.
- Absolute error, $L(e)=|e|$. The derivative is $P(Y<f) - P(Y>f) = 0$: the best $f$ is the **median**.
- Pinball loss, where being short costs $p$ and being over costs $1-p$:

$$L_p(e) = \max(p\,e,\;(p-1)\,e) \tag{1}$$

The derivative is $P(Y<f) - p = 0$: the best $f$ is the **quantile** of level $p$.

So "the forecast is 10" is not a complete sentence until we know which of these 10 is.

## The picture

1000 **simulated** waiting times, with a long tail.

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

y = column('waits.csv', 1)
edges = np.arange(31)
counts = np.array([np.sum((y >= e) & (y < e + 1)) for e in edges])
plt.figure(figsize=(9, 4.2)); plt.bar(edges + 0.5, counts, width=0.9, color=GRAY); plt.xlabel('minutes'); plt.ylabel('cases')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Do not trust the derivations: search for the best $f$ numerically, with a golden-section search, one loss at a time.

```python
def best(v, loss):
    lo, hi, r = v.min(), v.max(), (5 ** 0.5 - 1) / 2
    while hi - lo > 1e-6:
        a, b = hi - r * (hi - lo), lo + r * (hi - lo)
        if np.sum(loss(v - a)) < np.sum(loss(v - b)):
            hi = b
        else:
            lo = a
    return (lo + hi) / 2

p = 0.9
print(f'squared {best(y, lambda e: e * e):.2f}   absolute {best(y, np.abs):.2f}   pinball 0.9 {best(y, lambda e: np.maximum(p * e, (p - 1) * e)):.2f}')
```

```text
squared 6.22   absolute 4.52   pinball 0.9 12.87
```

## Check

The first two minima must be the mean and the median. The third has a catch: with 1000 values and $p=0.9$, $np=900$ is a whole number, and the pinball loss is **flat** between the 900th and the 901st value. Every number in that stretch is a 0.9 quantile, so the check compares the losses, not the positions.

```python
mean, med, q90 = y.mean(), np.median(y), np.quantile(y, 0.9)
print(f'mean {mean:.2f}, median {med:.2f}, quantile 0.9 {q90:.2f}')
check(abs(best(y, lambda e: e * e) - mean) < 0.01, 'squared error gives the mean')
check(abs(best(y, np.abs) - med) < 0.01, 'absolute error gives the median')
def pinball_loss(f):
    return np.mean(np.maximum(0.9 * (y - f), -0.1 * (y - f)))

sorted_y, found = np.sort(y), best(y, lambda e: np.maximum(0.9 * e, -0.1 * e))
print(f'flat from {sorted_y[899]:.2f} to {sorted_y[900]:.2f}; the search stopped at {found:.2f}')
check(abs(pinball_loss(found) - pinball_loss(q90)) < 1e-6, 'same loss as the quantile')
```

```text
mean 6.22, median 4.52, quantile 0.9 12.72
flat from 12.71 to 12.87; the search stopped at 12.87
```

### Answer

The one that the cost of errors asks for: here the mean is 6.22 minutes, the median 4.52 and the 0.9 quantile about 12.8. Same data, three correct forecasts.

## Limits

These are forecasts from a fixed distribution. In a series the distribution changes with what is known at time $T$: finding that conditional distribution is the work of the models that follow.

## Exercises

1. A shop loses 4 for each unit missing and 1 for each unit left over. Which quantile of the demand should it stock?
2. Why can MAE and RMSE rank two methods differently?

### Solutions

1. Missing costs $p=4/5$ of the total: the 0.8 quantile.
2. They reward different targets, median and mean, and RMSE weighs large errors more.

## Summary

- The full forecast is a distribution.
- Squared loss: mean. Absolute loss: median. Pinball loss: quantile.
