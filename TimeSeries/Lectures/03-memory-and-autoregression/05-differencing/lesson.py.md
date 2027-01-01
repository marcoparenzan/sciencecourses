# 3.5 Differencing

**Question.** How many differences, and of which kind?

**You need:** 3.4. **You get:** how to remove trend and season, and when to stop.

## The idea

Taking **differences** turns levels into changes:

$$\nabla y_t = y_t - y_{t-1}, \qquad \nabla_m y_t = y_t - y_{t-m} \tag{1}$$

$\nabla$ removes a straight trend (it becomes a constant) and turns a walk into noise. $\nabla_m$ removes a season that repeats.

Too many differences do harm. Differencing white noise gives $e_t - e_{t-1}$, which has **twice** the variance and an artificial $r_1 = -0.5$. Two signs that you went too far: the variance rises, and the first autocorrelation becomes strongly negative.

A useful habit: difference as little as makes the series look stationary, season first.

## The picture

The **simulated** daily energy, then $\nabla_7$, then $\nabla\nabla_7$.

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

y = column('energy.csv', 1)
s = y[7:] - y[:-7]
both = np.diff(s)
plt.figure(figsize=(9, 7))
for i, (v, color, name) in enumerate(((y, GRAY, 'y'), (s, BLUE, 'difference at lag 7'), (both, ORANGE, 'then at lag 1'))):
    plt.subplot(3, 1, i + 1); plt.plot(v, color=color, linewidth=0.8); plt.title(name)
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
def report(name, v):
    print(f'{name:<22} variance {v.var():8.1f}   r1 = {acf(v, 1)[1]:6.3f}')

walk, noise = column('walk.csv', 1), column('noise.csv', 1)
report('energy', y); report('  lag 7', s); report('  lag 7 then 1', both)
report('walk', walk); report('  one difference', np.diff(walk))
report('noise', noise); report('  one difference', np.diff(noise))
```

```text
energy                 variance   6087.7   r1 =  0.546
  lag 7                variance    446.8   r1 =  0.590
  lag 7 then 1         variance    362.6   r1 = -0.166
walk                   variance     61.2   r1 =  0.990
  one difference       variance      1.0   r1 = -0.000
noise                  variance      1.0   r1 = -0.019
  one difference       variance      2.0   r1 = -0.504
```

## Check

For noise the theory says: variance doubled, $r_1 = -0.5$.

```python
ratio = np.diff(noise).var() / noise.var()
print(f'variance ratio {ratio:.2f}')
check(abs(ratio - 2) < 0.2 and abs(acf(np.diff(noise), 1)[1] + 0.5) < 0.05, 'over-differencing signature')
```

```text
variance ratio 2.04
```

### Answer

As few as do the job. For the energy series a seasonal difference takes the variance from 6087.7 to 446.8, and one more ordinary difference to 362.6. For the walk one difference is right (variance 1.0, $r_1$ near 0). Differencing noise doubles its variance and gives $r_1 = -0.504$: too many.

## Limits

A trend that bends, or a season that grows, is not removed completely. A logarithm first (1.3) often helps.

## Exercises

1. Expand $\nabla\nabla_7 y_t$ into values of $y$.
2. A forecast of $\nabla y$ is made. How is $y_{T+2}$ obtained?

### Solutions

1. $y_t - y_{t-1} - y_{t-7} + y_{t-8}$.
2. $\hat y_{T+2} = y_T + \widehat{\nabla y}_{T+1} + \widehat{\nabla y}_{T+2}$: the differences are added back one after another.

## Summary

- Differences remove walks, trends and repeating seasons.
- A negative $r_1$ and a larger variance mean one too many.
