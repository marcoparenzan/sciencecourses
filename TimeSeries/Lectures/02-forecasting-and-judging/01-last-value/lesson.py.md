# 2.1 The last value

**Question.** When is "tomorrow will be like today" the best forecast there is?

**You need:** 1.4, 1.7. **You get:** the naive forecast and the series for which it is the best one.

## The idea

The **naive** forecast repeats the last value:

$$\hat y_{T+h|T} = y_T \tag{1}$$

For a random walk $y_{t} = y_{t-1}+e_t$ every future shock has mean zero, so $\mathrm E[y_{T+h}\mid y_1..y_T] = y_T$: nothing beats it. Its error at one step is the shock itself, with variance $\sigma^2$.

For white noise around a level, $y_t = \mu + e_t$, the same rule is poor. The error $y_{T+1}-y_T = e_{T+1}-e_T$ has variance $2\sigma^2$, while forecasting the mean of the past costs about $\sigma^2$. The naive forecast copies the last accident.

So the rule is not "simple therefore weak": it is optimal for one kind of series and wasteful for another. That is why it is the first **reference** every other method must beat.

## The picture

A **simulated** random walk and a **simulated** noise around 20, both with $\sigma=1$.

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

walk, noise = column('walk.csv', 1), column('noise.csv', 1)
t = np.arange(500)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t, walk, color=BLUE, linewidth=1); plt.title('random walk')
plt.subplot(2, 1, 2); plt.plot(t, noise, color=GRAY, linewidth=1); plt.title('noise around a level'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

One step ahead from every origin after the first 100 values: naive against the mean of the past.

```python
def one_step(y):
    naive = np.array([y[i] - y[i - 1] for i in range(100, len(y))])
    mean = np.array([y[i] - y[:i].mean() for i in range(100, len(y))])
    return np.sqrt(np.mean(naive ** 2)), np.sqrt(np.mean(mean ** 2))

for name, v in (('walk', walk), ('noise', noise)):
    naive, mean = one_step(v)
    print(f'{name:<6} RMSE: naive {naive:.3f}   mean of the past {mean:.3f}')
```

```text
walk   RMSE: naive 0.947   mean of the past 8.563
noise  RMSE: naive 1.409   mean of the past 0.989
```

## Check

On the noise the ratio of the two errors must be near $\sqrt2 = 1.414$.

```python
naive, mean = one_step(noise)
print(f'ratio on the noise: {naive / mean:.3f}')
check(abs(naive / mean - np.sqrt(2)) < 0.12, 'close to the square root of two')
```

```text
ratio on the noise: 1.425
```

### Answer

When the series is a random walk: there the naive forecast has RMSE 0.947 against 8.563 for the mean of the past. On noise around a level it loses, 1.409 against 0.989, a ratio of 1.425, close to $\sqrt2$. `Decimal64` gives the same figures.

## Limits

Real series are rarely pure walks or pure noise. Most sit between the two, which is where smoothing (part 4) lives.

## Exercises

1. A walk with drift: is the naive forecast still unbiased?
2. What is the variance of the naive error $h$ steps ahead on a walk, and on noise?

### Solutions

1. No: it misses the drift, on average by $h\,d$ at $h$ steps.
2. Walk: $h\sigma^2$. Noise: $2\sigma^2$ at every $h$.

## Summary

- Naive: repeat the last value.
- Best for a random walk, twice the variance of the mean on noise.
- It is a reference, not a joke.
