# 12.1 A known event: step, pulse, fade

**Question.** The price changed on day 120 and an advertisement ran on day 200. How is that written in a model?

**You need:** 1.6, 7.4. **You get:** three regressors that describe events.

## The idea

Part 9 looked for surprises nobody announced. Here the date is **known**, and the question is the size and shape of the effect. This is **intervention analysis** (Box and Tiao, 1975):

$$y_t = \mu + \omega\, x_t + N_t \tag{1}$$

$N_t$ is the series as it would be without the event, an ARMA; $x_t$ describes the event:

| Shape | $x_t$ | Meaning |
|---|---|---|
| **Step** | 0 before $T$, 1 from $T$ on | a permanent change |
| **Pulse** | 1 at $T$ only | one disturbed sample |
| **Fade** | $\delta^{\,t-T}$ from $T$ on, $0<\delta<1$ | a jump that dies out |

A step with its effect built up gradually is $\omega/(1-\delta B)$ applied to a step: it approaches $\omega/(1-\delta)$. Choose the shape **from knowledge of the event**, before looking at the numbers.

## The picture

**Simulated** daily orders and the three shapes.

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

y = column('campaign.csv', 1)
n = len(y)
step = (np.arange(n) >= 120).astype(float)
plt.figure(figsize=(9, 7))
plt.subplot(2, 1, 1); plt.plot(np.arange(n), y, color=GRAY, linewidth=1); plt.title('orders per day')
plt.subplot(2, 1, 2); plt.plot(np.arange(n), step, color=BLUE, linewidth=1.5); plt.plot(np.arange(n), decay(n, 200, 0.7), color=ORANGE, linewidth=1.5); plt.title('step at 120 and fade from 200'); plt.xlabel('day')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The tempting method: the average after minus the average before. It changes with the window chosen.

```python
for window in (5, 20, 80):
    change = y[120:120 + window].mean() - y[120 - window:120].mean()
    print(f'{window:3} days each side: {change:.1f}')
```

```text
  5 days each side: 10.6
 20 days each side: 9.8
 80 days each side: 9.7
```

## Check

How much can two averages differ when **nothing** happened? Compare windows of the same sizes inside the first 120 days.

```python
for window in (5, 20):
    changes = np.array([y[t:t + window].mean() - y[t - window:t].mean() for t in range(window, 120 - window)])
    spread = np.sqrt(np.mean(changes ** 2))
    print(f'{window:3} days, no event: typical difference {spread:.1f}')
    check(spread > 0.5, 'averages move by themselves')
```

```text
  5 days, no event: typical difference 3.4
 20 days, no event: typical difference 1.6
```

### Answer

The new price is a **step** from day 120, the advertisement a **fade** from day 200. The tempting comparison of averages says 10.6, 9.8 or 9.7 for the price depending on the window, while averages of 5 days move by about 3.4 when nothing happens at all (1.6 with 20 days). It gives a number and no idea of how far to trust it.

## Limits

Before and after says nothing about cause: something else may have changed on the same day. Events chosen because the series moved ("what happened around the jump?") give effects that are too large.

## Exercises

1. A shop was closed for one week. Which $x_t$?
2. What is the long-run effect of $\omega = 10$, $\delta = 0.8$ applied to a step?

### Solutions

1. A pulse on the weekly value, or a step that goes up at the reopening, on daily data.
2. $10 / (1 - 0.8) = 50$.

## Summary

- Step, pulse and fade describe known events.
- Two averages ignore the memory of the series.
