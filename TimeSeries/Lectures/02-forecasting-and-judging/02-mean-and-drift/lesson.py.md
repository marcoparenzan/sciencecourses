# 2.2 Mean and drift

**Question.** A series wanders but tends to rise: how much of the rise belongs in the forecast?

**You need:** 2.1. **You get:** two more reference forecasts.

## The idea

The **mean** forecast uses all the past with equal weight, $\hat y_{T+h} = \bar y_T$. It is the constant with the smallest sum of squared errors on the past, and it suits a series that keeps returning to one level.

The **drift** forecast adds to the last value the average step taken so far:

$$\hat y_{T+h} = y_T + h\,\frac{y_T - y_1}{T-1} \tag{1}$$

It is the straight line through the first and the last observation, continued. The numerator of the slope is the sum of all the changes, $\sum_{t=2}^{T}(y_t-y_{t-1}) = y_T-y_1$, so the slope is the mean change. For a walk with drift $d$, $y_t = d + y_{t-1}+e_t$, that is the natural estimate of $d$.

Note what it ignores: every value between the first and the last.

## The picture

A **simulated** walk with a drift of 0.3 per step.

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

y, t = column('driftwalk.csv', 1), np.arange(500)
T0, H = 400, 100
h = np.arange(1, H + 1)
past = y[:T0]
forecasts = {'mean': (np.full(H, past.mean()), GREEN), 'naive': (np.full(H, past[-1]), ORANGE),
             'drift': (past[-1] + h * (past[-1] - past[0]) / (len(past) - 1), PURPLE)}
plt.figure(figsize=(9, 4.5))
plt.plot(t, y, color=GRAY, linewidth=1, label='data')
for name, (f, color) in forecasts.items():
    plt.plot(t[T0:], f, color=color, linewidth=2, label=name)
plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

One picture is one experiment (2.7). Ten origins, forecasting 20 steps from each.

```python
errors = {'mean': [], 'naive': [], 'drift': []}
for T in range(300, 481, 20):
    past, actual, k = y[:T], y[T:T + 20], np.arange(1, 21)
    errors['mean'].append(mae(actual, past.mean()))
    errors['naive'].append(mae(actual, past[-1]))
    errors['drift'].append(mae(actual, past[-1] + k * (past[-1] - past[0]) / (T - 1)))
print('MAE: ' + ', '.join(f'{n} {np.mean(v):.2f}' for n, v in errors.items()))
```

```text
MAE: mean 39.34, naive 2.71, drift 2.71
```

## Check

The slope of equation (1) must equal the mean of the changes.

```python
slope, changes = (y[-1] - y[0]) / (len(y) - 1), np.diff(y).mean()
print(f'slope {slope:.4f}, mean change {changes:.4f}')
check(abs(slope - changes) < 1e-12, 'same number')
```

```text
slope 0.1806, mean change 0.1806
```

### Answer

On this series, all of it: drift and naive both have a MAE of 2.71 at ten origins, the mean 39.34. The slope is 0.18 per step, so over 20 steps drift adds only a few units, and the noise of the walk is larger than that gain.

## Limits

A drift estimated from the two ends is sensitive to where the series starts and stops. A straight line continued for a long horizon is a strong claim about the future.

## Exercises

1. Why is the mean forecast so poor here?
2. If the series had a level and no trend, which of the three would you keep?

### Solutions

1. The series has left its old values behind: their average is far below the present level.
2. The mean.

## Summary

- Mean: all the past, equal weights.
- Drift: last value plus the average change.
- The right reference depends on what the series does.
