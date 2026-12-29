# 22.6 Kalman's filter as repeated projection

**Question.** How are a prediction and a noisy measurement combined?

**You need:** 10.7, 22.2. **You get:** the filter as weighted least squares, one step at a time.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
```

```python
rng = np.random.default_rng(20)
n = 60
F = np.array([[1, 1], [0, 1]])
Q = np.array([[0.001, 0], [0, 0.001]])
R = 9
truth = 0.5 * np.arange(n)
seen = np.array([v + 3 * rng.standard_normal() for v in truth])
state = np.zeros(2)
P = np.array([[100.0, 0], [0, 100]])
estimate, speed = np.zeros(n), np.zeros(n)
for k in range(n):
    state = F @ state
    P = F @ P @ F.T + Q
    s = P[0, 0] + R
    gain = np.array([P[0, 0] / s, P[1, 0] / s])
    surprise = seen[k] - state[0]
    state = state + surprise * gain
    P = P - np.outer(gain, P[0])
    estimate[k], speed[k] = state
plt.figure(figsize=(9, 4.5))
plt.plot(np.arange(n), seen, 'o', color=GRAY, markersize=4, label='measured')
plt.plot(np.arange(n), truth, '--', color=BLACK, label='true position')
plt.plot(np.arange(n), estimate, color=BLUE, linewidth=2, label='filtered')
plt.xlabel('step'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Predict with the model, then correct by the **surprise** $z - H\hat x$:

$$K = PH^\mathsf{T}(HPH^\mathsf{T} + R)^{-1}, \qquad \hat x \leftarrow \hat x + K(z - H\hat x), \qquad P \leftarrow (I - KH)P \tag{1}$$

It is the orthogonal projection of the state on the measurements, in the inner product of the covariances.

## Compute

```python
def error(e):
    return np.sqrt(np.mean((e[10:] - truth[10:]) ** 2))

print(f'rms error: measurements {num(error(seen), 2)}, filter {num(error(estimate), 2)}')
print(f'estimated speed {num(speed[-1], 3)}')
```

```text
rms error: measurements 3.51, filter 1.51
estimated speed 0.545
```

## Check

```python
check(error(estimate) < error(seen) / 1.7, 'much better than raw data')
check(abs(speed[-1] - 0.5) < 0.2, 'speed recovered though never measured')
print('filtered')
```

```text
filtered
```

### Answer

As a weighted average whose weights come from the two covariances.

## Limits

It needs a linear model and known noise levels; curved models use approximations.

## Exercises

1. $R \to 0$: what is $K$ for the position?
2. $R \to \infty$?

### Solutions

1. 1: believe the measurement.
2. 0: believe the prediction.

## Summary

- Trust is allotted by covariance.
