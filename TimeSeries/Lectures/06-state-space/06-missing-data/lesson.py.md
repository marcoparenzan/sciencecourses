# 6.6 Missing data

**Question.** The sensor was silent for thirty samples. What do we know in the meantime?

**You need:** 6.3. **You get:** filtering through gaps.

## The idea

The filter handles a missing $y_t$ with no trick: **predict, and do not update**.

$$x \leftarrow Fx, \qquad P \leftarrow FPF^\top + Q \tag{1}$$

The estimate follows the model and its uncertainty grows, by $Q$ at each step for a level: honestly saying that we know less. At the first new value the gain is large, and the filter catches up quickly.

Compare with filling the gap beforehand, by repeating the last value or interpolating: the filled numbers then look like measurements, the model believes them, and the uncertainty shrinks when it should grow. Interpolation also reads the value after the gap (2.8).

## The picture

Samples 100 to 129 removed. In the library and in NumPy a missing value is `NaN`.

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

full, t = column('level.csv', 1), np.arange(300)
y = full.copy()
y[100:130] = np.nan
result = local_level(y, 1, 9, None, 400)
level, spread = result['x'][:, 0], 1.96 * np.sqrt(result['P'][:, 0, 0])
x = t[60:180]
plt.figure(figsize=(9, 4.5)); plt.fill_between(x, level[60:180] - spread[60:180], level[60:180] + spread[60:180], color=BLUE, alpha=0.25)
plt.plot(x, level[60:180], color=BLUE, linewidth=2, label='filtered'); plt.plot(x, full[60:180], 'o', color=GRAY, markersize=3, label='data (100-129 hidden)')
plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for i in (99, 100, 114, 129, 130, 140):
    print(f't = {i}: level {level[i]:.2f}, half width of the band {spread[i]:.2f}')
```

```text
t = 99: level 55.62, half width of the band 3.12
t = 100: level 55.62, half width of the band 3.69
t = 114: level 55.62, half width of the band 8.21
t = 129: level 55.62, half width of the band 11.18
t = 130: level 52.18, half width of the band 5.22
t = 140: level 48.77, half width of the band 3.13
```

## Check

During the gap the variance must grow by exactly $Q=1$ per step.

```python
variance = result['P'][:, 0, 0]
check(np.allclose(np.diff(variance[100:130]), 1), 'variance grows by Q')
print(f'variance before the gap {variance[99]:.2f}, at its end {variance[129]:.2f}')
```

```text
variance before the gap 2.54, at its end 32.54
```

### Answer

The level stays at its last estimate, 55.62, and the half width of the 95 % band grows from 3.12 to 11.18 over the thirty missing samples (the variance rises by exactly $Q=1$ each step). The first new value brings the estimate to 52.18 and halves the band; ten samples later it is back to 3.13.

## Limits

Assumes the gap has nothing to do with the values. A sensor that fails when readings are high gives a biased picture that no filter repairs.

## Exercises

1. What is the forecast during the gap?
2. Irregularly spaced samples: how would $Q$ depend on the distance $\Delta t$?

### Solutions

1. The last filtered level, with a growing variance.
2. Proportionally: $Q\,\Delta t$ for a random walk.

## Summary

- Missing value: predict only.
- The uncertainty grows, as it should.
