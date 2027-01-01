# 6.1 Hidden state and measurement

**Question.** What we record is not quite what is going on. How do we write both down?

**You need:** 1.4, 2.1. **You get:** the two equations of a state space model.

## The idea

A **state space model** separates two things:

$$\text{state: } x_t = F\,x_{t-1} + w_t, \quad w_t\sim N(0,Q) \tag{1}$$
$$\text{measurement: } y_t = H\,x_t + v_t, \quad v_t\sim N(0,R) \tag{2}$$

The **state** $x_t$ is what evolves: a level, a level and a slope, a position and a speed. We never see it. The **measurement** $y_t$ is a noisy view of it.

$Q$ is how much the world changes by itself; $R$ is how bad the instrument is. Their ratio decides everything that follows: when $Q$ is large compared with $R$, trust the new measurement; when it is small, trust the past.

Trends, seasons, ARMA models and many others can be written in this form, and one algorithm serves them all.

## The picture

The simplest case, $F=H=1$, on **simulated** data with $Q=1$ and $R=9$.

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

y, x, t = column('level.csv', 1), column('level.csv', 2), np.arange(300)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, 'o', color=GRAY, markersize=3, label='measurement y'); plt.plot(t, x, color='#000000', linewidth=2, label='state x')
plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Because this data is simulated we know the state, and can recover the two variances.

```python
print(f'Q from the state changes {np.diff(x).var():.2f}, R from measurement minus state {(y - x).var():.2f}')
```

```text
Q from the state changes 1.18, R from measurement minus state 8.98
```

## Check

Without knowing the state: $\nabla y_t = w_t + v_t - v_{t-1}$, so $\mathrm{Var}(\nabla y) = Q + 2R$ and the lag-1 autocovariance is $-R$.

```python
d = np.diff(y)
c = d - d.mean()
g0, g1 = np.sum(c * c) / len(d), np.sum(c[1:] * c[:-1]) / len(d)
r, q = -g1, g0 + 2 * g1
print(f'from y alone: Q = {q:.2f}, R = {r:.2f}')
check(abs(r - 9) < 2.5 and 0 < q < 3, 'close to 1 and 9')
```

```text
from y alone: Q = 2.59, R = 8.03
```

### Answer

We write what **evolves** and what is **seen** as two equations. With the truth column, the changes of the state have variance 1.18 and the measurement errors 8.98 (recipe: 1 and 9). From $y$ alone the same method of moments gives $R=8.03$ but $Q=2.59$: the small variance is hard to separate from the large one. Lesson 6.7 does better.

## Limits

The state is a modelling choice, not a thing found in the data. With real data the truth column does not exist.

## Exercises

1. Write position and speed with constant speed as $F$ and $H$.
2. What does $R=0$ mean?

### Solutions

1. $x=(s, v)^\top$, $F=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $H=(1, 0)$.
2. A perfect instrument: the measurement is the observed part of the state.

## Summary

- A hidden state that evolves, seen through noise.
- $Q$ and $R$ say what to trust.
