# 12.6 Transfer function models and leading indicators

**Question.** Does knowing the boiler make the forecast of the temperature better?

**You need:** 12.5, 2.7. **You get:** a model with an input, and forecasts that use it.

## The idea

Writing all the $v_k$ is wasteful. A ratio of two short polynomials gives them all:

$$y_t = c + \frac{\omega_0 + \dots + \omega_s B^s}{1-\delta_1 B - \dots - \delta_r B^r}\,x_{t-b} + N_t \tag{1}$$

with $N_t$ an ARMA. From 12.5: delay $b$, a geometric tail $\Rightarrow r = 1$, one starting weight $\Rightarrow s = 0$. The **gain** $\sum\omega / (1-\sum\delta)$ is the long-run effect.

With delay $b$ the forecast up to $b$ steps ahead uses only inputs **already measured**: $x$ is a **leading indicator**. Further ahead, $x$ itself must be forecast or planned.

## The picture

The first 400 values: the model is estimated on the first 300, judged on the rest.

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

x, y = column('heating.csv', 1), column('heating.csv', 2)
plt.figure(figsize=(9, 3.6)); plt.plot(np.arange(len(y)), y, color=GRAY, linewidth=1); plt.plot([300, 300], [y.min(), y.max()], color=ORANGE, linewidth=1.5); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

$b=3$, $s=0$, $r=1$, AR(1) noise.

```python
def transfer(params, yy, xx):
    """Residual sum of squares for delta and phi; c and omega by least squares after whitening."""
    delta, phi = params
    if abs(delta) >= 0.99 or abs(phi) >= 0.99:
        return 1e300, None
    n = len(yy)
    z = np.zeros(n)
    for t in range(n):
        z[t] = xx[t] + (delta * z[t - 1] if t else 0)
    lagged = np.concatenate([np.zeros(3), z[:n - 3]])
    X = np.array([np.ones(n), lagged]).T
    yw, Xw = yy[1:] - phi * yy[:-1], X[1:] - phi * X[:-1]
    beta = np.linalg.lstsq(Xw, yw, rcond=None)[0]
    e = yw - Xw @ beta
    return e @ e, beta

delta, phi = nelder_mead(lambda p: transfer(p, y[:300], x[:300])[0], [0.3, 0.0])
c, omega = transfer((delta, phi), y[:300], x[:300])[1]
print(f'c {c:.2f}, omega {omega:.3f}, delta {delta:.3f}, phi {phi:.2f}, gain {omega / (1 - delta):.2f}')
```

```text
c 4.89, omega 2.036, delta 0.690, phi 0.55, gain 6.56
```

## Check

Forecasts 1, 2 and 3 steps ahead from every origin after 300, against an autoregression that sees only $y$ (the rule of 2.7).

```python
z = np.zeros(len(y))
for t in range(len(y)):
    z[t] = x[t] + (delta * z[t - 1] if t else 0)
effect = c + omega * np.concatenate([np.zeros(3), z[:-3]])
noise = y - effect
m = y[:300].mean()
d = y[:300] - m
g = np.array([np.sum(d[k:] * d[:len(d) - k]) for k in range(4)]) / 300
a = np.linalg.solve(np.array([[g[abs(i - j)] for j in range(3)] for i in range(3)]), g[1:])
with_, without, origins = np.zeros(3), np.zeros(3), 0
for t in range(300, len(y) - 2):
    history = list(y[:t])
    for h in range(3):
        history.append(m + sum(a[i] * (history[-1 - i] - m) for i in range(3)))
        with_[h] += (y[t + h] - effect[t + h] - noise[t - 1] * phi ** (h + 1)) ** 2
        without[h] += (y[t + h] - history[-1]) ** 2
    origins += 1
for h in range(3):
    print(f'{h + 1} ahead, RMSE: with the boiler {np.sqrt(with_[h] / origins):.2f}, without {np.sqrt(without[h] / origins):.2f}')
check(np.all(with_ < without), 'the input helps at every step')
```

```text
1 ahead, RMSE: with the boiler 0.79, without 2.21
2 ahead, RMSE: with the boiler 0.91, without 3.08
3 ahead, RMSE: with the boiler 0.93, without 3.79
```

### Answer

Very much. One step ahead the error falls from 2.21 to 0.79, and three steps ahead from 3.79 to 0.93: with a delay of 3 the boiler already holds what the room will do. The fit recovers the recipe ($\omega = 2.03$, $\delta = 0.69$, gain 6.55 against 6.67). The Python cell, which estimates the noise by a simpler least squares, finds a slightly different $\phi$ and the same errors.

## Limits

The comparison is fair only because the delay is 3: at 4 steps the forecast would need an input not yet measured. An input that is itself hard to forecast can make the model worse than no input.

## Exercises

1. Which $b$, $r$, $s$ describe an effect that starts at once and stops after two samples?
2. With a delay of 0, what must be supplied to forecast one step ahead?

### Solutions

1. $b = 0$, $r = 0$, $s = 2$.
2. The input at the time being forecast: a plan or a forecast of it.

## Summary

- Delay, numerator and denominator describe the whole response.
- A delayed input is a leading indicator.
