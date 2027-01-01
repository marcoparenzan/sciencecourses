# 6.4 The steady state: back to smoothing

**Question.** The gain settles to a constant. Which constant, and what do we get then?

**You need:** 6.3, 4.2. **You get:** why exponential smoothing is a Kalman filter.

## The idea

In the local level model the predicted variance obeys $P_{t+1} = P_t R/(P_t+R) + Q$, independent of the data. It converges to the fixed point

$$P = \frac{Q + \sqrt{Q^2 + 4QR}}{2}, \qquad K = \frac{P}{P+R} \tag{1}$$

Once the gain is constant, the update reads $\mu_t = \mu_{t-1} + K(y_t-\mu_{t-1})$: **simple exponential smoothing** with $\alpha = K$ (4.2). So smoothing is the long-run behaviour of the optimal filter for a walk plus noise, and $\alpha$ is a statement about the ratio $Q/R$ alone:

$$\alpha = K(Q/R) \tag{2}$$

The filter adds two things smoothing did not have: the right behaviour at the **start**, and a **variance**.

## The picture

The steady gain as a function of $Q/R$.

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

ratio = 10 ** (-3 + np.arange(61) / 10)

def steady(q, r=1.0):
    p = (q + np.sqrt(q * q + 4 * q * r)) / 2
    return p / (p + r)

plt.figure(figsize=(9, 4.2)); plt.semilogx(ratio, steady(ratio), color=BLUE, linewidth=2); plt.xlabel('Q / R'); plt.ylabel('steady gain = alpha')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Filter and smoothing side by side, with $Q=1$, $R=9$.

```python
alpha = steady(1.0, 9.0)
filtered = local_level(y := column('level.csv', 1), 1, 9, None, 400)['x'][:, 0]
level, gaps = y[0], []
for i in range(len(y)):
    level += alpha * (y[i] - level)
    gaps.append(abs(filtered[i] - level))
print(f'alpha {alpha:.4f}; gap at t=0 {gaps[0]:.1e}, t=5 {gaps[5]:.1e}, t=20 {gaps[20]:.1e}, t=50 {gaps[50]:.1e}')
```

```text
alpha 0.2824; gap at t=0 0.0e+00, t=5 1.5e-01, t=20 9.6e-04, t=50 4.5e-08
```

## Check

The fixed point satisfies its equation.

```python
p = (1 + np.sqrt(37)) / 2
check(abs(p - (p * 9 / (p + 9) + 1)) < 1e-12, 'Riccati fixed point')
print(f'P = {p:.3f}, K = {p / (p + 9):.3f}')
```

```text
P = 3.541, K = 0.282
```

### Answer

It settles at $K=0.282$ ($P=3.541$), and there the filter **is** exponential smoothing with $\alpha=0.282$. With a vague start the two differ at first: the gap is 0.15 after 5 steps, 0.001 after 20, $4.5\cdot10^{-8}$ after 50. In `float` it reads 0 by then: the difference is below what the type can resolve near 55.

## Limits

The equivalence holds for this model. Holt and Holt-Winters correspond to richer state models, with constraints among their parameters.

## Exercises

1. Which $Q/R$ gives $\alpha=0.5$?
2. Why does the gap fall faster for a larger $Q/R$?

### Solutions

1. From $K=P/(P+R)$ with $K=0.5$: $P=R$, and $P=PR/(P+R)+Q$ gives $Q=R/2$.
2. A larger gain forgets the start faster: the error is multiplied by $1-K$ each step.

## Summary

- The gain converges and depends on $Q/R$ only.
- In the limit the filter is exponential smoothing.
