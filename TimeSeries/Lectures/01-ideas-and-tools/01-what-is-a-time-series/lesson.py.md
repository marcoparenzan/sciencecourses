# 1.1 What makes data a time series

**Question.** What do we lose if we shuffle the rows of a table of measurements?

**You need:** mean and variance. **You get:** the idea of a process in time, used by the whole course.

## The idea

A **time series** is a list of values indexed by time, $y_1, y_2, \dots, y_n$. The index is not a label: it says which value came **before** which.

The theory reads the list as **one outcome of a random process** $\{Y_t\}$: a family of random variables, one for each instant. Had the world run again we would have seen another list. The process is described by

$$\mu_t = \mathrm E[Y_t], \qquad \gamma(t,s) = \mathrm{Cov}(Y_t, Y_s) \tag{1}$$

In most statistics the observations are **independent**, so $\gamma(t,s)=0$ for $t\ne s$ and their order carries nothing. In a time series $\gamma(t,s)\ne0$: the past says something about the future. Forecasting lives on that.

We have only one outcome, so we must assume that something stays the same as time passes, and estimate it from different stretches of the one list. That assumption, **stationarity**, is lesson 1.4.

## The picture

200 days of a **simulated** temperature, and the same 200 numbers in random order.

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

y, mixed = column('temperature.csv', 1), column('temperature.csv', 2)
day = np.arange(len(y))
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(day, y, color=BLUE, linewidth=1); plt.ylabel('degrees'); plt.title('in time order')
plt.subplot(2, 1, 2); plt.plot(day, mixed, color=GRAY, linewidth=1); plt.ylabel('degrees'); plt.xlabel('day'); plt.title('shuffled')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Three summaries that ignore the order, and one that does not: the **lag-1 autocorrelation**, the correlation of each value with the one before,

$$\rho_1 = \frac{\sum_{t=2}^{n} (y_t-\bar y)(y_{t-1}-\bar y)}{\sum_{t=1}^{n} (y_t-\bar y)^2} \tag{2}$$

```python
def describe(name, v):
    rho1 = np.sum((v[1:] - v.mean()) * (v[:-1] - v.mean())) / np.sum((v - v.mean()) ** 2)
    print(f'{name:<9} {v.dtype.name:<9} mean {v.mean():.3f}  variance {v.var():.3f}  max {v.max():.2f}  rho1 {rho1:.3f}')

describe('in order', y)
describe('shuffled', mixed)
describe('in order', column('temperature.csv', 1, np.float32))
```

```text
in order  float64   mean 21.478  variance 5.555  max 27.35  rho1 0.891
shuffled  float64   mean 21.478  variance 5.555  max 27.35  rho1 -0.019
in order  float32   mean 21.478  variance 5.555  max 27.35  rho1 0.891
```

## Check

Equation (2), written out, must give what the library gives. And shuffling must leave mean and variance as they were.

```python
def rho1_by_hand(v):
    mean = sum(v) / len(v)
    top = sum((v[t] - mean) * (v[t - 1] - mean) for t in range(1, len(v)))
    return top / sum((x - mean) ** 2 for x in v)

check(abs(rho1_by_hand(y) - np.corrcoef(y[1:], y[:-1])[0, 1]) < 0.02, 'close to the correlation of the pairs')
check(abs(y.mean() - mixed.mean()) < 1e-9, 'same mean')
print('checked')
```

```text
checked
```

### Answer

The order, and with it everything a forecast can use. Mean, variance and largest value do not move; $\rho_1$ falls from 0.891 to $-0.019$. Two tables with the same rows can be two different series.

## Limits

Equation (2) sees only straight-line dependence between neighbours. A series can depend on its past in curved ways, or at a distance (a week, a year), with $\rho_1$ near zero.

## Exercises

1. Reverse the series in time. What happens to mean, variance and $\rho_1$?
2. Take the values two days apart, $y_1, y_3, y_5, \dots$ Is $\rho_1$ larger or smaller?

### Solutions

```python
describe('reversed', y[::-1])
describe('every 2nd', y[::2])
```

```text
reversed  float64   mean 21.478  variance 5.555  max 27.35  rho1 0.891
every 2nd float64   mean 21.525  variance 5.496  max 26.80  rho1 0.761
```

1. Nothing changes, not even $\rho_1$: the neighbouring pairs are the same, read the other way. Correlation does not know the direction of time.
2. Smaller, 0.761: neighbours in the new list are two days apart, and memory fades with distance.

## Summary

- A time series is data whose order carries information.
- It is read as one outcome of a random process.
- Shuffling keeps the distribution of the values and destroys the dependence between them.
