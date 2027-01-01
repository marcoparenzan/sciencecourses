# 3.4 Stationarity

**Question.** Will the level and the spread seen in the past still hold tomorrow?

**You need:** 1.4, 3.2. **You get:** two tests that start from opposite hypotheses.

## The idea

Most models in this part assume **stationarity**: mean, variance and autocorrelations do not change with time. Without it there is no "the" mean to estimate.

Two classical tests, which ask the question from opposite sides:

- **ADF** (augmented Dickey-Fuller). Regress the change on the previous level:
$$\nabla y_t = c + \rho\, y_{t-1} + \sum_{i=1}^{k}\delta_i \nabla y_{t-i} + e_t \tag{1}$$
 Null hypothesis: $\rho = 0$, a **unit root** (a walk). A very negative $t$-statistic rejects it. Under the null it does **not** follow the usual Student table: the 5 % value is $-2.86$.
- **KPSS**. Null hypothesis: **stationary**. It measures how far the partial sums of $y-\bar y$ wander. Large values reject; the 5 % value is 0.463.

Read them together. ADF rejects and KPSS does not: stationary. The opposite: difference. Both or neither: the data cannot say, or the truth is something else, such as a trend or a break.

## The picture

Four **simulated** series.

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

series = ('noise', 'ar2', 'walk', 'driftwalk')
plt.figure(figsize=(9, 7))
for i, name in enumerate(series):
    plt.subplot(4, 1, i + 1); plt.plot(column(name + '.csv', 1), color=BLUE, linewidth=0.8); plt.title(name)
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
def adf(v, k):
    d = np.diff(v)
    x = np.array([np.concatenate(([1.0, v[t]], d[t - k:t][::-1])) for t in range(k, len(d))])
    target = d[k:]
    beta = ols(x, target)
    sigma2 = np.sum((target - x @ beta) ** 2) / (len(target) - x.shape[1])
    return beta[1] / np.sqrt(sigma2 * np.linalg.inv(x.T @ x)[1, 1])

def kpss(v, k):
    c = v - v.mean()
    n = len(v)
    gamma = [np.sum(c[i:] * c[:n - i]) / n for i in range(k + 1)]
    long_run = gamma[0] + 2 * sum((1 - i / (k + 1)) * gamma[i] for i in range(1, k + 1))
    return np.sum(np.cumsum(c) ** 2) / (n * n * long_run)

for name in series:
    v = column(name + '.csv', 1)
    a, s = adf(v, 4), kpss(v, 5)
    print(f"{name:<10} ADF {a:7.2f} ({'rejects the walk' if a < -2.86 else 'keeps the walk'})   KPSS {s:5.2f} ({'rejects stationarity' if s > 0.463 else 'keeps stationarity'})")
```

```text
noise      ADF   -8.98 (rejects the walk)   KPSS  0.24 (keeps stationarity)
ar2        ADF   -9.42 (rejects the walk)   KPSS  0.06 (keeps stationarity)
walk       ADF   -0.97 (keeps the walk)   KPSS  3.17 (rejects stationarity)
driftwalk  ADF   -0.96 (keeps the walk)   KPSS  8.02 (rejects stationarity)
```

## Check

After one difference the walk must look stationary to both.

```python
d = np.diff(column('walk.csv', 1))
print(f'differenced walk: ADF {adf(d, 4):.2f}, KPSS {kpss(d, 5):.2f}')
check(adf(d, 4) < -2.86 and kpss(d, 5) < 0.463, 'stationary')
```

```text
differenced walk: ADF -9.89, KPSS 0.11
```

### Answer

The tests give evidence, not a promise. Noise and AR are judged stationary by both; the two walks are judged not stationary by both (ADF $-0.97$, KPSS 3.17 for the walk). One difference turns the walk into a series both accept.

## Limits

Both tests are weak with short series and with memory close to a unit root: 0.98 and 1 look alike. A sudden change of level can mimic a walk.

## Exercises

1. A series with a straight-line trend plus noise: what does differencing do to the noise?
2. Why is it dangerous to rely on one test only?

### Solutions

1. $e_t - e_{t-1}$: the trend becomes a constant, and the noise doubles its variance and gains $r_1=-0.5$.
2. Each one, alone, cannot tell "no evidence against" from "true".

## Summary

- ADF assumes a walk, KPSS assumes stationarity.
- Agreeing tests say something; disagreeing ones say "look closer".
