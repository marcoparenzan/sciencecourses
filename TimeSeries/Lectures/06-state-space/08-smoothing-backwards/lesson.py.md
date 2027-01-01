# 6.8 Smoothing backwards

**Question.** Knowing what came after, what was the level back then?

**You need:** 6.6, 6.3. **You get:** the best estimate of the past, using everything.

## The idea

The filter estimates $x_t$ from $y_1..y_t$. A **smoother** uses all $n$ values. Rauch, Tung and Striebel (1965) do it in a backward pass over the stored filter results:

$$C_t = P_{t|t}F^\top P_{t+1|t}^{-1} \tag{1}$$
$$x_{t|n} = x_{t|t} + C_t\,(x_{t+1|n} - x_{t+1|t}) \tag{2}$$
$$P_{t|n} = P_{t|t} + C_t\,(P_{t+1|n}-P_{t+1|t})\,C_t^\top \tag{3}$$

The smoothed variance is never larger than the filtered one, and the curve no longer lags behind.

It reads the future, so it is a tool to **describe** and to repair gaps in old data, never to forecast or to test a forecast.

## The picture

Filtered and smoothed level, with the same gap as 6.6.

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

def kalman(y, F, Q, H, R, x0, P0):
    """Scalar observation. Returns predictions, their variances, filtered states and covariances, gains, predicted states and covariances, log-likelihood."""
    x, P = np.array(x0, dtype=float), np.array(P0, dtype=float)
    out = {k: [] for k in ('pred', 'var', 'x', 'P', 'gain', 'xp', 'Pp')}
    loglik = 0.0
    for value in y:
        x = F @ x
        P = F @ P @ F.T + Q
        out['xp'].append(x.copy()); out['Pp'].append(P.copy())
        pred, var = H @ x, H @ P @ H + R
        out['pred'].append(pred); out['var'].append(var)
        gain = np.zeros(len(x))
        if not np.isnan(value):
            gain = P @ H / var
            x = x + gain * (value - pred)
            A = np.eye(len(x)) - np.outer(gain, H)
            P = A @ P @ A.T + R * np.outer(gain, gain)
            loglik -= 0.5 * (np.log(2 * np.pi * var) + (value - pred) ** 2 / var)
        out['x'].append(x.copy()); out['P'].append(P.copy()); out['gain'].append(gain)
    result = {k: np.array(v) for k, v in out.items()}
    result['loglik'] = loglik
    return result

def local_level(y, q, r, x0=None, p0=1e4):
    one = np.array([[1.0]])
    return kalman(y, one, np.array([[q]]), np.array([1.0]), r, [y[0] if x0 is None else x0], [[p0]])

def local_trend(y, q_level, q_slope, r, p0=1e4):
    F = np.array([[1.0, 1.0], [0.0, 1.0]])
    return kalman(y, F, np.diag([q_level, q_slope]), np.array([1.0, 0.0]), r, [y[0], 0.0], np.eye(2) * p0)

y, truth, t = column('level.csv', 1), column('level.csv', 2), np.arange(300)
y = y.copy()
y[100:130] = np.nan
f = local_level(y, 1, 9, None, 400)
filtered = f['x'][:, 0]
xs, Ps = f['x'][:, 0].copy(), f['P'][:, 0, 0].copy()
for i in range(len(y) - 2, -1, -1):
    c = f['P'][i, 0, 0] / f['Pp'][i + 1, 0, 0]
    xs[i] = f['x'][i, 0] + c * (xs[i + 1] - f['xp'][i + 1, 0])
    Ps[i] = f['P'][i, 0, 0] + c * c * (Ps[i + 1] - f['Pp'][i + 1, 0, 0])
plt.figure(figsize=(9, 4.5)); plt.plot(t[60:180], truth[60:180], color='#000000', label='true'); plt.plot(t[60:180], filtered[60:180], color=ORANGE, label='filtered')
plt.plot(t[60:180], xs[60:180], color=BLUE, linewidth=2, label='smoothed'); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
def rms(e, a, b):
    return np.sqrt(np.mean((e[a:b] - truth[a:b]) ** 2))

print(f'all samples: filtered {rms(filtered, 0, 300):.2f}, smoothed {rms(xs, 0, 300):.2f}')
print(f'in the gap:  filtered {rms(filtered, 100, 130):.2f}, smoothed {rms(xs, 100, 130):.2f}')
print(f'variance at t=115: smoothed {Ps[115]:.2f}')
```

```text
all samples: filtered 1.89, smoothed 1.76
in the gap:  filtered 3.71, smoothed 4.06
variance at t=115: smoothed 9.01
```

## Check

At the last instant smoother and filter coincide: there is no future left.

```python
check(abs(xs[-1] - filtered[-1]) < 1e-9, 'same at the end')
print(f'{xs[-1]:.3f}')
```

```text
59.862
```

### Answer

Over all samples the error drops from 1.89 (filtered) to 1.76 (smoothed), and in the middle of the gap the variance is 9.0, about half of the filtered one. Inside **this** gap, though, the smoothed curve is worse, 4.06 against 3.71: it joins the two ends, and this particular path wandered elsewhere. Smoothing is better on average, not in every case.

## Limits

It must not feed a backtest. And it is only as good as the model and its variances.

## Exercises

1. In a long gap of a random walk, what shape has the smoothed mean?
2. Where is the smoothed variance in the gap largest?

### Solutions

1. A straight line between the two ends.
2. In the middle of the gap.

## Summary

- A backward pass uses the whole series.
- Smaller errors, no lag, and only for the past.
