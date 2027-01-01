# 6.3 The Kalman filter

**Question.** How are a prediction and a measurement combined, and how sure are we afterwards?

**You need:** 6.2. **You get:** predict and update, one step at a time.

## The idea

Kalman (1960). Keep the estimate $x$ and its covariance $P$. At each step:

**Predict** with the model; uncertainty grows:
$$x \leftarrow Fx, \qquad P \leftarrow FPF^\top + Q \tag{1}$$

**Update** with the measurement; uncertainty shrinks:
$$S = HPH^\top + R, \quad K = PH^\top S^{-1}, \quad x \leftarrow x + K(y - Hx), \quad P \leftarrow (I-KH)P \tag{2}$$

$y-Hx$ is the **innovation**, the surprise. The **gain** $K$ is the share of it that is believed: prediction uncertainty against measurement noise. With one state, $K = P/(P+R)$.

For a linear model with Gaussian noise this is exactly the conditional distribution of the state: no method does better.

## The picture

The filtered level with its 95 % band, and the gain in time.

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

y, t = column('level.csv', 1), np.arange(60)
result = local_level(y[:60], 1, 9, 30, 400)
estimate, spread = result['x'][:, 0], 1.96 * np.sqrt(result['P'][:, 0, 0])
gain = result['gain'][:, 0]
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.fill_between(t, estimate - spread, estimate + spread, color=BLUE, alpha=0.25); plt.plot(t, estimate, color=BLUE, linewidth=2); plt.plot(t, y[:60], 'o', color=GRAY, markersize=4); plt.title('filtered level')
plt.subplot(2, 1, 2); plt.plot(t, gain, 'o-', color=ORANGE, markersize=3); plt.title('gain K'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The filter for one state, written generically.

```python
x, p, q, r = 30.0, 400.0, 1.0, 9.0
print('t, predicted variance, gain, filtered level')
for i in range(6):
    p += q
    k = p / (p + r)
    x += k * (y[i] - x)
    print(f'{i:3} {p:8.2f} {k:6.3f} {x:8.2f}')
    p *= 1 - k
```

```text
t, predicted variance, gain, filtered level
  0   401.00  0.978    48.62
  1     9.80  0.521    49.05
  2     5.69  0.387    49.70
  3     4.49  0.333    51.50
  4     3.99  0.307    51.42
  5     3.77  0.295    49.95
```

## Check

The innovations of a well specified filter are white noise.

```python
full = local_level(y, 1, 9, 30, 400)
z = ((y - full['pred']) / np.sqrt(full['var']))[10:]
c = z - z.mean()
q = len(z) * (len(z) + 2) * sum((np.sum(c[k:] * c[:-k]) / np.sum(c * c)) ** 2 / (len(z) - k) for k in range(1, 16))
print(f'standardised innovations: variance {z.var():.2f}, Ljung-Box Q = {q:.1f} (5 % limit 25.0)')
check(q < 30.6, 'no memory left')
```

```text
standardised innovations: variance 1.05, Ljung-Box Q = 17.5 (5 % limit 25.0)
```

### Answer

Predict, then correct by a share $K$ of the surprise. Starting with a vague guess the first gain is 0.978 (believe the data), and after five steps it is near 0.3. The standardised innovations have variance 1.05 and show no memory (Ljung-Box not significant), as they should for a well specified filter.

## Limits

Linear and Gaussian. Curved models need the extended or particle filters, not covered here. The library uses the Joseph form of the covariance update, which stays symmetric in finite precision.

## Exercises

1. What is $K$ when $P\gg R$, and when $P\ll R$?
2. Does the gain depend on the data?

### Solutions

1. Near 1; near 0.
2. No: in this linear Gaussian model $P$ and $K$ depend only on $F, H, Q, R$ and the start.

## Summary

- Predict: uncertainty grows. Update: it shrinks.
- The gain weighs surprise by trust.
