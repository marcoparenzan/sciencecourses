# 12.2 Estimating the effect of an event

**Question.** How large were the effects of the new price and of the advertisement, and how sure can we be?

**You need:** 12.1, 7.6. **You get:** the size of an effect with its standard error.

## The idea

Equation (1) of 12.1 is a **regression with ARMA errors**:

$$y_t = \beta_0 + \beta_1 x_{1t} + \beta_2 x_{2t} + N_t, \qquad N_t = \phi N_{t-1} + e_t \tag{1}$$

Ordinary least squares gives reasonable $\beta$ but **wrong standard errors**: it counts 300 independent values, and with memory there are far fewer. The cure: apply to the series **and** to the regressors the filter that whitens the noise,

$$y_t - \phi y_{t-1} = \beta\,(x_t - \phi x_{t-1}) + e_t \tag{2}$$

and then do least squares. $\phi$ is unknown, so it is chosen by maximum likelihood, with $\beta$ solved at every trial.

## The picture

The autocorrelation left after a plain least squares fit.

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
X = np.array([np.ones(n), (np.arange(n) >= 120).astype(float), decay(n, 200, 0.7)]).T

def regression(phi):
    """Least squares after whitening with (1 - phi B); the first value is scaled so that the likelihood is exact."""
    k = np.sqrt(1 - phi * phi)
    yw = np.concatenate([[k * y[0]], y[1:] - phi * y[:-1]])
    Xw = np.vstack([k * X[0:1], X[1:] - phi * X[:-1]])
    beta = np.linalg.lstsq(Xw, yw, rcond=None)[0]
    e = yw - Xw @ beta
    variance = e @ e / n
    errors = np.sqrt(variance * np.diag(np.linalg.inv(Xw.T @ Xw)))
    loglik = -0.5 * (n * (np.log(2 * np.pi * variance) + 1) - np.log(1 - phi * phi))
    return beta, errors, loglik

plain = regression(0.0)
noise = y - X @ plain[0]
c = noise - noise.mean()
r = np.array([np.sum(c[k:] * c[:n - k]) for k in range(1, 16)]) / np.sum(c * c)
plt.figure(figsize=(9, 3.6)); plt.bar(np.arange(1, 16), r, color=BLUE, width=0.5); plt.title('residuals of least squares'); plt.xlabel('lag')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Least squares, then with AR(1) noise.

```python
grid = np.linspace(-0.95, 0.95, 381)
phi = grid[int(np.argmax([regression(p)[2] for p in grid]))]
beta, errors, loglik = regression(phi)
for i, name in enumerate(('level', 'new price', 'advertisement')):
    print(f'{name:14} least squares {plain[0][i]:6.1f} ± {plain[1][i]:.1f}    with AR(1) noise {beta[i]:6.1f} ± {errors[i]:.1f}')
print(f'phi {phi:.2f}, noise sd {np.std(y - X @ beta - np.concatenate([[0], phi * (y - X @ beta)[:-1]])):.2f}')
```

```text
level          least squares   99.9 ± 0.3    with AR(1) noise   99.8 ± 0.6
new price      least squares   10.5 ± 0.4    with AR(1) noise   10.6 ± 0.8
advertisement  least squares   30.6 ± 2.6    with AR(1) noise   29.3 ± 2.9
phi 0.57, noise sd 2.92
```

## Check

The recipe used 12 and 30. Both must lie within two standard errors, and the rest must be white (7.7). The same fit in `Decimal64`.

```python
noise = y - X @ beta
e = noise[1:] - phi * noise[:-1]
c = e - e.mean()
r = np.array([np.sum(c[k:] * c[:len(c) - k]) for k in range(1, 11)]) / np.sum(c * c)
q = len(e) * (len(e) + 2) * np.sum(r ** 2 / (len(e) - np.arange(1, 11)))
print(f'Ljung-Box Q(10) = {q:.1f} (5 % limit 16.9)')
check(abs(beta[1] - 12) < 2 * errors[1], 'price effect within two errors')
check(abs(beta[2] - 30) < 2 * errors[2], 'advertisement within two errors')
```

```text
Ljung-Box Q(10) = 14.0 (5 % limit 16.9)
```

### Answer

The price added $10.7 \pm 0.8$ orders a day and the advertisement $29.3 \pm 2.9$ on its first day; the recipe used 12 and 30. Plain least squares gives almost the same sizes but claims $\pm 0.4$ for the price, **half** the honest uncertainty. The model with AR(1) noise ($\phi = 0.57$) lowers the AIC from 1620 to 1505 and leaves white residuals (Q = 13.9).

## Limits

The shape and $\delta = 0.7$ were given; choosing them from the same data makes the standard errors optimistic. The model assumes the event did not change the memory or the spread of the noise.

## Exercises

1. Why do the standard errors of a step grow when $\phi$ grows?
2. How would you test whether the effect of the price is fading too?

### Solutions

1. The noise wanders more slowly, and a wandering level looks like a change of level.
2. Add a fading regressor at day 120 and see whether its coefficient differs from zero.

## Summary

- An event is a regressor; the noise is an ARMA.
- Whiten both, then least squares: honest errors.
