# 2.9 Horizon, gap and retraining

**Question.** How far ahead, with what delay, and how often refitted: does the test match the real job?

**You need:** 2.7. **You get:** the three choices that make a backtest match its use.

## The idea

A backtest must imitate the work the forecast will do.

- **Horizon** $h$: how far ahead the decision looks. Errors grow with it. On a random walk the error variance is $h\sigma^2$. On a stationary series it grows and then **stops**, at the variance of the series: far enough ahead, the past says nothing more than the average.
- **Gap**: if data arrive late, at time $T$ the newest value is $y_{T-g}$, and the forecast really spans $g+h$ steps.
- **Retraining**: refit at every origin, or keep the parameters for months. Refitting adapts; keeping is cheaper and shows how quickly a model ages.

For an AR(1), $y_t = c+\varphi y_{t-1}+e_t$:

$$\mathrm{Var}(e_{T+h|T}) = \sigma^2\,\frac{1-\varphi^{2h}}{1-\varphi^2} \tag{1}$$

## The picture

The error of one-to-forty steps ahead: a **simulated** walk and a **simulated** AR(1) with $\varphi=0.85$, $\sigma=1$.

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

walk, ar = column('walk.csv', 1), column('ar1.csv', 1)
h = np.arange(1, 41)

def naive(past, n):
    return np.full(n, past[-1])

def fitted(past, n):
    c = past - past.mean()
    phi = np.sum(c[1:] * c[:-1]) / np.sum(c * c)
    return past.mean() + phi ** np.arange(1, n + 1) * c[-1]

def horizon_rmse(y, method):
    errors = np.array([y[T:T + 40] - method(y[:T], 40) for T in range(200, len(y) - 39)])
    return np.sqrt(np.mean(errors ** 2, axis=0))

on_walk, on_ar = horizon_rmse(walk, naive), horizon_rmse(ar, fitted)
plt.figure(figsize=(9, 4.5))
plt.plot(h, on_walk, 'o', color=ORANGE, markersize=4, label='walk, naive'); plt.plot(h, np.sqrt(h), '--', color=ORANGE, label='sqrt(h)')
plt.plot(h, on_ar, 'o', color=BLUE, markersize=4, label='AR(1), fitted'); plt.plot(h, np.sqrt((1 - 0.85 ** (2 * h)) / (1 - 0.85 ** 2)), '--', color=BLUE, label='equation (1)')
plt.xlabel('steps ahead h'); plt.ylabel('RMSE'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

A delay of 5 steps, and parameters frozen at the first 200 values against parameters refitted at every origin. One step of horizon.

```python
head = ar[:200] - ar[:200].mean()
phi0, mean0 = np.sum(head[1:] * head[:-1]) / np.sum(head * head), ar[:200].mean()
for gap in (0, 5):
    refit = np.mean([abs(ar[T + gap] - fitted(ar[:T], gap + 1)[-1]) for T in range(200, len(ar) - gap)])
    kept = np.mean([abs(ar[T + gap] - (mean0 + phi0 ** (gap + 1) * (ar[T - 1] - mean0))) for T in range(200, len(ar) - gap)])
    print(f'gap {gap}: refitted MAE {refit:.3f}   frozen MAE {kept:.3f}')
```

```text
gap 0: refitted MAE 0.872   frozen MAE 0.877
gap 5: refitted MAE 1.576   frozen MAE 1.589
```

## Check

Far ahead, the error of the stationary series must approach its own standard deviation.

```python
print(f'RMSE at h = 40: {on_ar[39]:.3f}; standard deviation of the series: {ar.std():.3f}')
check(abs(on_ar[39] / ar.std() - 1) < 0.15, 'the forecast has become the average')
```

```text
RMSE at h = 40: 2.055; standard deviation of the series: 1.982
```

### Answer

Only if the three choices copy the real job. Here a delay of 5 steps raises the MAE from 0.87 to 1.58, while freezing the parameters costs almost nothing, because this simulated series does not change. The error of the walk keeps growing; that of the AR series levels off at 2.06, close to its standard deviation of 1.98.

## Limits

The AR series here was built with constant parameters, so freezing costs almost nothing. Real series change, and then the difference between the two columns is the thing to watch.

## Exercises

1. A forecast is used to order stock that takes two weeks to arrive. What are $g$ and $h$?
2. Why must errors at large $h$ from overlapping origins not be treated as independent?

### Solutions

1. $g$ is the delay with which data arrive, $h$ the two weeks until the goods are there.
2. Origins one step apart share almost all their future values: 500 of them are far fewer independent experiments.

## Summary

- Match horizon, delay and refitting to the real use.
- Walk errors grow as $\sqrt h$; stationary errors level off.
