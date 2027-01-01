# 6.2 The local level model

**Question.** A level that wanders and is measured badly: what is the best estimate of it now?

**You need:** 6.1. **You get:** the simplest state space model and its forecast.

## The idea

$$\mu_t = \mu_{t-1}+w_t, \qquad y_t = \mu_t + v_t \tag{1}$$

A random walk seen through white noise. Two extremes are familiar: with $R=0$ the state is the measurement and the best forecast is the **naive** one; with $Q=0$ the level is constant and the best estimate is the **mean** of all values.

In between, the estimate must be a weighted average of the past with fading weights. We are about to see that the **Kalman filter** computes the right weights, and that in the long run they are those of exponential smoothing.

Keep the three estimates of the level apart: **predicted** $\mu_{t|t-1}$ (before seeing $y_t$), **filtered** $\mu_{t|t}$ (after), **smoothed** $\mu_{t|n}$ (after seeing everything, 6.8).

## The picture

Naive, mean and filter estimates of the level.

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
mean = np.array([y[:i + 1].mean() for i in range(300)])
filtered = local_level(y, 1, 9)['x'][:, 0]
plt.figure(figsize=(9, 4.5)); plt.plot(t, truth, color='#000000', linewidth=2, label='true level'); plt.plot(t, y, color=GRAY, linewidth=0.6, label='naive (the data)')
plt.plot(t, mean, color=ORANGE, label='mean so far'); plt.plot(t, filtered, color=BLUE, label='filtered'); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
def rms(e):
    return np.sqrt(np.mean((e - truth) ** 2))

print(f'RMS error on the level: naive {rms(y):.2f}, mean {rms(mean):.2f}, filtered {rms(filtered):.2f}')
```

```text
RMS error on the level: naive 3.01, mean 4.07, filtered 1.59
```

## Check

The two extremes: $R=0$ gives back the data, $Q=0$ gives the running mean.

```python
naive = local_level(y, 1, 0, 0.0, 1e7)['x'][:, 0]
flat = local_level(y, 0, 9, 0.0, 1e9)['x'][:, 0]
check(np.max(np.abs(naive - y)) < 1e-9, 'R = 0 is the naive estimate')
check(abs(flat[-1] - y.mean()) < 1e-3, 'Q = 0 is the mean')
print(f'{flat[-1]:.3f} and {y.mean():.3f}')
```

```text
54.966 and 54.966
```

### Answer

A weighted compromise. The root mean square error on the true level is 3.01 for the naive estimate, 4.07 for the mean of all past values and **1.59** for the filtered level, the same in `double` and `Decimal64`. With $R=0$ the filter gives the data back; with $Q=0$ it ends at 54.966, the mean.

## Limits

Gaussian noise and known variances are assumed. A sudden jump of the level is followed slowly.

## Exercises

1. Why is the mean so poor here?
2. What is the forecast 10 steps ahead?

### Solutions

1. The level wanders, so old values describe a level that is gone.
2. The filtered level now: a random walk has no drift to add.

## Summary

- Walk plus noise.
- Between the naive forecast and the mean.
