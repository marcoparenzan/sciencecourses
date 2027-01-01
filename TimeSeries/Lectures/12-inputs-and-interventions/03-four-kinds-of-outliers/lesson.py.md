# 12.3 Four kinds of outliers

**Question.** A value is strange. Was the sensor wrong, or did the process really receive a blow?

**You need:** 12.1, 3.7. **You get:** what each kind of disturbance does to an autoregression.

## The idea

For a series that follows $y_t = \phi y_{t-1} + e_t$, four disturbances of size $\omega$ at time $T$ (Fox, 1972; Tsay, 1988):

| Kind | Added to $y_{T+k}$ | Added to the residual $e_{T+k}$ |
|---|---|---|
| **Additive** | $\omega$ at $k=0$ | $\omega$, then $-\phi\omega$ |
| **Innovational** | $\omega\phi^k$ | $\omega$ only |
| **Level shift** | $\omega$ | $\omega$, then $(1-\phi)\omega$ |
| **Temporary change** | $\omega\delta^k$ | $\omega$, then $(\delta-\phi)\delta^{k-1}\omega$ |

An **additive** outlier is a wrong reading: correct it. An **innovational** one is a real blow that the process remembers: it is part of the history. The residuals carry the **signature** that tells them apart. When $\delta = \phi$ the last and the second are the **same shape**, and no method can separate them.

## The picture

The four shapes in the series and in the residuals, $\phi = 0.7$, $\delta = 0.9$.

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

def nelder_mead(f, start, step=0.2, iterations=400):
    """The minimum of f by the simplex method, enough for a few parameters."""
    n = len(start)
    simplex = [np.array(start, dtype=float)] + [np.array(start, dtype=float) + step * np.eye(n)[i] for i in range(n)]
    values = [f(p) for p in simplex]
    for it in range(iterations):
        order = sorted(range(n + 1), key=lambda i: values[i])
        simplex, values = [simplex[i] for i in order], [values[i] for i in order]
        if values[-1] - values[0] < 1e-10:
            break
        centre = sum(simplex[:-1]) / n
        mirror = centre + (centre - simplex[-1])
        fm = f(mirror)
        if fm < values[0]:
            far = centre + 2 * (centre - simplex[-1])
            ff = f(far)
            simplex[-1], values[-1] = (far, ff) if ff < fm else (mirror, fm)
        elif fm < values[-2]:
            simplex[-1], values[-1] = mirror, fm
        else:
            near = centre + 0.5 * (simplex[-1] - centre)
            fn = f(near)
            if fn < values[-1]:
                simplex[-1], values[-1] = near, fn
            else:
                simplex = [simplex[0]] + [simplex[0] + 0.5 * (p - simplex[0]) for p in simplex[1:]]
                values = [values[0]] + [f(p) for p in simplex[1:]]
    return simplex[int(np.argmin(values))]

def decay(n, at, delta):
    x = np.zeros(n)
    x[at:] = delta ** np.arange(n - at)
    return x

def ar1_fit(y):
    c = y - y.mean()
    return np.sum(c[1:] * c[:-1]) / np.sum(c * c)

n, at, phi = 30, 5, 0.7
shapes = {'Additive': np.eye(n)[at], 'Innovational': decay(n, at, phi), 'LevelShift': (np.arange(n) >= at).astype(float), 'Temporary': decay(n, at, 0.9)}
plt.figure(figsize=(9, 8))
for i, (name, shape) in enumerate(shapes.items()):
    residual = shape - np.concatenate([[0], phi * shape[:-1]])
    plt.subplot(4, 2, 2 * i + 1); plt.bar(np.arange(n), shape, color=BLUE, width=0.6); plt.title(name + ': series')
    plt.subplot(4, 2, 2 * i + 2); plt.bar(np.arange(n), residual, color=ORANGE, width=0.6); plt.title('residuals')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

For a disturbance at a known time, its size is a least squares fit of the signature to the residuals:

$$\hat\omega = \frac{\sum_k s_k\, e_{T+k}}{\sum_k s_k^2}, \qquad \tau = \frac{\hat\omega}{\sigma}\sqrt{\textstyle\sum_k s_k^2} \tag{1}$$

The **simulated** series has a disturbance at 220: which shape fits best?

```python
y = column('disturbed.csv', 1)
c = y - 50
e = c - np.concatenate([[0], 0.7 * c[:-1]])
line = ''
for name, shape in (('Additive', np.eye(400)[220]), ('Innovational', decay(400, 220, 0.7)), ('LevelShift', (np.arange(400) >= 220).astype(float)), ('Temporary', decay(400, 220, 0.9))):
    s = (shape - np.concatenate([[0], 0.7 * shape[:-1]]))[220:250]
    cross, square = s @ e[220:250], s @ s
    line += f' {name} {cross / square:.1f} (t {cross / np.sqrt(square):.1f})'
print(line)
```

```text
 Additive 2.7 (t 3.3) Innovational 5.7 (t 5.7) LevelShift 6.6 (t 12.6) Temporary 8.1 (t 8.9)
```

## Check

The residual signatures of the table, from the shapes.

```python
level = (np.arange(10) >= 3).astype(float)
signature = level - np.concatenate([[0], 0.7 * level[:-1]])
print('level shift in the residuals: ' + ' '.join(f'{v:.1f}' for v in signature))
check(abs(signature[3] - 1) < 1e-12 and abs(signature[9] - 0.3) < 1e-12, '1, then 1 - phi')
```

```text
level shift in the residuals: 0.0 0.0 0.0 1.0 0.3 0.3 0.3 0.3 0.3 0.3
```

### Answer

The shapes tell. At sample 220 the level shift fits best, with a size of 6.6 and a t value of 12.6, far above the temporary change (8.9), the innovational (5.7) and the additive (3.3). The recipe did change the level there, by 7. A wrong reading would have left the signature $\omega, -\phi\omega$ and nothing else.

## Limits

The table needs the right $\phi$, and here it was given, as were the time and the mean. The next lesson drops the time; estimating the model on a disturbed series is the hard part.

## Exercises

1. A counter is reset and restarts from a new base. Which kind?
2. With $\phi = 0$, which two kinds coincide?

### Solutions

1. A level shift.
2. Additive and innovational: with no memory a blow and a wrong reading look the same.

## Summary

- Additive, innovational, level shift, temporary.
- Each leaves its own signature in the residuals.
