# 3.6 The random walk and its traps

**Question.** Two series rise. One returns to its line after a shock, the other does not. Which is which?

**You need:** 1.4, 3.4. **You get:** drift against trend, and why the difference matters.

## The idea

Two ways to go up:

$$\text{trend plus noise: } y_t = a + d\,t + e_t \qquad \text{walk with drift: } y_t = y_{t-1} + d + e_t \tag{1}$$

The second can be written $y_t = y_0 + d\,t + \sum_{s\le t} e_s$: the same line, plus the **sum** of all past shocks.

In the first, a shock is forgotten at once, and far forecasts keep a constant uncertainty. In the second, a shock stays for ever, and uncertainty grows as $\sqrt h$. The pictures can look alike; the consequences do not.

To remove the trend: **subtract a fitted line** in the first case, **difference** in the second. Using the wrong remedy leaves a residual with its own artificial memory.

## The picture

A **simulated** walk with drift, and a line with noise built to rise at the same rate.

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

walk, e = column('driftwalk.csv', 1), column('walk.csv', 1)
t = np.arange(500)
shocks = np.diff(e)
line = 50 + 0.3 * t + 3 * shocks[t % len(shocks)]
plt.figure(figsize=(9, 4.5)); plt.plot(t, walk, color=BLUE, label='walk with drift'); plt.plot(t, line, color=ORANGE, label='trend plus noise'); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Remove a fitted line from each, and differencing from each. Then look at $r_1$.

```python
def detrend(v):
    x = np.arange(len(v)) - (len(v) - 1) / 2
    return v - v.mean() - x * np.sum(x * (v - v.mean())) / np.sum(x * x)

for name, v in (('walk', walk), ('line', line)):
    print(f'{name}: line removed r1 = {acf(detrend(v), 1)[1]:6.3f}   differenced r1 = {acf(np.diff(v), 1)[1]:6.3f}')
```

```text
walk: line removed r1 =  0.993   differenced r1 =  0.066
line: line removed r1 =  0.000   differenced r1 = -0.469
```

## Check

The right remedy leaves nothing: $r_1$ near zero.

```python
check(abs(acf(np.diff(walk), 1)[1]) < 0.1, 'walk: difference')
check(abs(acf(detrend(line), 1)[1]) < 0.1, 'line: detrend')
print('checked')
```

```text
checked
```

### Answer

The one with trend plus noise returns; the walk does not. Removing a line from the walk leaves $r_1 = 0.993$, the shocks still piled up, while differencing leaves 0.066. For the line it is the opposite: removing it leaves 0.000, differencing creates $-0.469$.

## Limits

With a short series the two cannot be told apart reliably. What is known about the process often decides better than a test.

## Exercises

1. A shock of +10 at time 100: how much of it remains at time 200 in each model?
2. Which model does the drift method (2.2) match?

### Solutions

1. Trend plus noise: nothing. Walk: all of it.
2. The walk with drift.

## Summary

- A trend forgets shocks; a walk keeps them.
- Detrend the first, difference the second.
