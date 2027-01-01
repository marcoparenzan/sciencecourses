# 2.5 Percentage and scaled errors

**Question.** How can errors be compared across series of different sizes, including series with zeros?

**You need:** 2.4. **You get:** MAPE, its traps, and MASE.

## The idea

The **percentage** error divides by the observation:

$$\mathrm{MAPE} = \frac{100}{n}\sum \left|\frac{y_t-\hat y_t}{y_t}\right| \tag{1}$$

Easy to explain, and fragile. It is undefined when $y_t = 0$, huge when $y_t$ is near zero, and lopsided: forecasting 0 can never cost more than 100 %, forecasting too high can cost any amount. A method that forecasts low is favoured.

The **scaled** error divides instead by how hard the series is, measured on the training data by the error of the (seasonal) naive forecast:

$$\mathrm{MASE} = \frac{\mathrm{MAE}}{\frac{1}{n-m}\sum_{t=m+1}^{n}|y_t-y_{t-m}|} \tag{2}$$

MASE below 1: better than repeating. It has no units, and zeros do no harm.

## The picture

**Simulated** daily sales of a spare part: many days with none.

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

def mae(a, f):
    return np.mean(np.abs(a - f))

def rmse(a, f):
    return np.sqrt(np.mean((a - f) ** 2))

y = column('demand.csv', 1)
plt.figure(figsize=(9, 4.2)); plt.bar(np.arange(len(y)), y, width=0.9, color=GRAY); plt.xlabel('day'); plt.ylabel('units')
plt.show()
print(f'{np.sum(y == 0)} days of {len(y)} with no sale, mean {y.mean():.2f}')
```

![Figure 1](lesson.py_images/cell-004-1.png)

```text
41 days of 200 with no sale, mean 1.60
```

## Compute

Two forecasts for the last 50 days: always zero, and the mean of the first 150.

```python
train, test = y[:150], y[150:]
scale = np.mean(np.abs(np.diff(train)))
for name, level in (('zero', 0.0), ('mean', train.mean())):
    error = np.mean(np.abs(test - level))
    mape = 'undefined' if np.any(test == 0) else f'{100 * np.mean(np.abs((test - level) / test)):.1f}'
    print(f'{name}: MAE {error:.3f}  MAPE {mape}  MASE {error / scale:.3f}')
```

```text
zero: MAE 1.360  MAPE undefined  MASE 1.095
mean: MAE 0.909  MAPE undefined  MASE 0.732
```

Where there are no zeros, MAPE exists and still leans to one side. For one observation of 100:

```python
for f in (50.0, 150.0, 0.0, 300.0):
    print(f'actual 100, forecast {f:3.0f}: percentage error {abs(100 - f):.0f} %')
```

```text
actual 100, forecast  50: percentage error 50 %
actual 100, forecast 150: percentage error 50 %
actual 100, forecast   0: percentage error 100 %
actual 100, forecast 300: percentage error 200 %
```

## Check

The in-sample naive forecast, scored by (2), has MASE 1 by construction.

```python
e = column('energy.csv', 1)
mase = np.mean(np.abs(e[7:] - e[:-7])) / np.mean(np.abs(e[7:] - e[:-7]))
print(f'seasonal naive scored on its own training data: MASE {mase:.3f}')
check(abs(mase - 1) < 1e-9, 'one by construction')
```

```text
seasonal naive scored on its own training data: MASE 1.000
```

### Answer

With a scaled error. MAPE cannot even be computed here, 41 days of 200 having no sale. MASE can: 0.732 for the mean level, 1.095 for "always zero", and it means the same on any series.

## Limits

MASE needs a training series that changes: a constant one gives a zero denominator. With mostly zeros, point forecasts are themselves a poor summary; quantiles (part 10) say more.

## Exercises

1. Which forecast wins on MAE here, and is it useful to a warehouse?
2. Why is MASE comparable across series?

### Solutions

1. The mean, 0.909 against 1.360. Neither says when a part is needed; a warehouse wants a quantile of the demand (1.7).
2. It is a ratio of two errors in the same units, both on the same series.

## Summary

- MAPE: avoid with zeros or small values, and remember its lean.
- MASE: error measured against repeating; below 1 is better.
