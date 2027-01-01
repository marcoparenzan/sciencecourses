# 6.5 The local linear trend

**Question.** How does a filter estimate a speed that it never measures?

**You need:** 6.3, 4.4. **You get:** a state with two components.

## The idea

The state holds level and slope:

$$x_t = \begin{pmatrix}\mu_t\\ \beta_t\end{pmatrix}, \quad F = \begin{pmatrix}1&1\\0&1\end{pmatrix}, \quad H = \begin{pmatrix}1&0\end{pmatrix} \tag{1}$$

Only the level is measured. The slope is learnt from the **covariance** between the two: after a prediction, an error in the slope has already produced an error in the level, so a surprise in the level corrects both. The gain is a vector, one entry per state.

Forecasting $h$ steps ahead is running (1) without updates: $\hat y_{T+h} = \mu_T + h\,\beta_T$, with a variance that grows quickly because the slope itself is uncertain and keeps changing.

## The picture

Level and slope of the series whose slope changes twice (0.8, then −0.3, then 0.5).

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

y, t = column('trend.csv', 1), np.arange(200)
result = local_trend(y, 0.01, 0.01, 4)
level, slope = result['x'][:, 0], result['x'][:, 1]
spread = 1.96 * np.sqrt(result['P'][:, 1, 1])
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t, y, color=GRAY); plt.plot(t, level, color=BLUE, linewidth=2); plt.title('level')
plt.subplot(2, 1, 2); plt.fill_between(t[5:], slope[5:] - spread[5:], slope[5:] + spread[5:], color=BLUE, alpha=0.25); plt.plot(t[5:], slope[5:], color=BLUE, linewidth=2)
plt.plot(t, np.where(t < 70, 0.8, np.where(t < 130, -0.3, 0.5)), '--', color='#000000'); plt.title('slope, with the true one dashed'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print('   '.join(f't={i}: slope {slope[i]:.2f}' for i in (69, 129, 199)))
```

```text
t=69: slope 1.01   t=129: slope -0.18   t=199: slope 0.56
```

## Check

On an exact line the slope is found exactly.

```python
line = 5 + 0.7 * np.arange(200)
end = local_trend(line, 0.01, 0.01, 4, 1e8)['x'][-1]
print(f'level {end[0]:.3f}, slope {end[1]:.3f}')
check(abs(end[1] - 0.7) < 1e-3, 'slope recovered')
```

```text
level 144.300, slope 0.700
```

### Answer

Through the covariance between level and slope. The filter reads slopes of 1.01 at $t=69$, −0.18 at $t=129$ and 0.56 at the end, where the recipe has 0.8, −0.3 and 0.5: the right story, with noise and some delay. On an exact line it finds 0.700.

## Limits

A sharp change of slope is learnt gradually. The variances here were chosen by hand (6.7).

## Exercises

1. What happens with the slope noise set to 0?
2. Which gain entry corrects the slope?

### Solutions

1. The slope becomes constant and the filter behaves like a regression line that never forgets.
2. The second one.

## Summary

- Unmeasured states are learnt through covariances.
- One filter, any number of states.
