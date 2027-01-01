# 6.7 Likelihood and the choice of the variances

**Question.** $Q$ and $R$ are not given. Can the data choose them?

**You need:** 6.3. **You get:** estimating Q and R from the data.

## The idea

Before seeing $y_t$ the filter announces its distribution: normal with mean $Hx_{t|t-1}$ and variance $S_t$. The probability density of what actually came, multiplied over time, is the **likelihood** of the parameters. Its logarithm is

$$\ln L = -\frac12\sum_t\left(\ln 2\pi S_t + \frac{v_t^2}{S_t}\right), \qquad v_t = y_t - Hx_{t|t-1} \tag{1}$$

This is the **prediction error decomposition**. Maximise it over $Q$ and $R$. It rewards small errors and honest variances at once: announcing a huge $S_t$ avoids surprises but pays in the first term.

Search the variances on a logarithmic scale: they are positive, and their magnitude matters.

## The picture

The log-likelihood along $Q$, with $R$ at its true value 9.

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

y = column('level.csv', 1)

def loglik(q, r, v=y):
    level, p, total = v[0], 1e4, 0.0
    for value in v:
        p += q
        s = p + r
        total -= 0.5 * (np.log(2 * np.pi * s) + (value - level) ** 2 / s)
        k = p / s
        level += k * (value - level)
        p *= 1 - k
    return total

qs = 10 ** (-2 + np.arange(41) / 15)
plt.figure(figsize=(9, 4.2)); plt.semilogx(qs, np.array([loglik(q, 9) for q in qs]), color=BLUE, linewidth=2); plt.xlabel('Q'); plt.ylabel('log-likelihood')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Both variances, searched with the simplex over their logarithms.

```python
centre, width = np.array([0.0, 0.0]), 4.0
for _ in range(9):
    offsets = width * np.linspace(-1, 1, 7)
    grid = [centre + np.array([a, b]) for a in offsets for b in offsets]
    centre = max(grid, key=lambda p: loglik(np.exp(p[0]), np.exp(p[1])))
    width /= 2.5
q, r = np.exp(centre)
p = (q + np.sqrt(q * q + 4 * q * r)) / 2
print(f'Q = {q:.2f}, R = {r:.2f}, log-likelihood {loglik(q, r):.2f} (at the true 1 and 9: {loglik(1, 9):.2f})')
print(f'implied alpha {p / (p + r):.3f}')
```

```text
Q = 1.09, R = 9.22, log-likelihood -813.28 (at the true 1 and 9: -813.38)
implied alpha 0.290
```

## Check

The maximum must be at least as high as the true values.

```python
check(loglik(q, r) >= loglik(1, 9) - 1e-9, 'a maximum')
check(abs(r - 9) < 2.5 and 0.3 < q < 3, 'near the recipe')
print('checked')
```

```text
checked
```

### Answer

Yes. Maximum likelihood gives $Q=1.09$ and $R=9.21$, close to the recipe and far better than the moments of 6.1, with an implied $\alpha$ of 0.290. Its log-likelihood, −813.28, is slightly above the one of the true values, −813.38: the data cannot tell the two apart.

## Limits

With short series the surface is flat and the estimates are very uncertain; one of the variances may go to zero. The start has little weight here because the initial variance is large, but it does enter (1).

## Exercises

1. Why search logarithms?
2. Can log-likelihoods of two different series be compared?

### Solutions

1. They are positive by construction and can differ by orders of magnitude.
2. No: it depends on the length and the units of the data.

## Summary

- The filter gives the likelihood for free.
- Maximise it to estimate the variances.
