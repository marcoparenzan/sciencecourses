# 8.7 Several series together: VAR

**Question.** Two series influence each other. How to forecast both at once?

**You need:** 3.4, 8.5. **You get:** autoregression of a vector.

## The idea

A **vector autoregression** (Sims, 1980) makes $y_t$ a vector:

$$\mathbf y_t = \mathbf c + A_1 \mathbf y_{t-1} + \dots + A_p \mathbf y_{t-p} + \mathbf e_t \tag{1}$$

Entry $A_1[i,j]$ says how series $j$ yesterday moves series $i$ today. Each equation is an ordinary regression on the same inputs, so least squares does it, one equation at a time.

If adding the past of $x$ reduces the errors of $y$, $x$ is said to **Granger-cause** $y$: it helps to forecast, which is not the same as causing.

The price: $k$ series and $p$ lags need $k^2p$ coefficients.

## The picture

**Simulated**: $x_t = 1 + 0.6x_{t-1}+e$, $y_t = 0.5 + 0.4x_{t-1}+0.5y_{t-1}+e$.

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

def acf(y, lags):
    c = y - y.mean()
    return np.array([np.sum(c[k:] * c[:len(c) - k]) for k in range(lags + 1)]) / np.sum(c * c)

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def variances(e, omega, alpha, beta):
    """Conditional variances of GARCH(1,1), started at the mean square. The parameters may be arrays: one column per candidate."""
    v = np.mean(e * e) + 0 * (omega + alpha + beta)
    out = [v]
    for shock in e[:-1].tolist():
        v = omega + alpha * shock * shock + beta * v
        out.append(v)
    return np.array(out)

def garch_loglik(e, omega, alpha, beta):
    v = variances(e, omega, alpha, beta)
    square = (e * e).reshape([len(e)] + [1] * (v.ndim - 1))
    return -0.5 * np.sum(np.log(2 * np.pi * v) + square / v, axis=0)

def fit_garch(e):
    """Variance targeting: omega = s2 (1 - alpha - beta). Grid on (alpha, beta), refined."""
    s2 = np.mean(e * e)
    centre, width = np.array([0.25, 0.65]), 0.3
    best = -np.inf, 0.0, 0.0
    for _ in range(6):
        a = np.array([centre[0] + width * i / 5 for i in range(-5, 6) for j in range(-5, 6)])
        b = np.array([centre[1] + width * j / 5 for i in range(-5, 6) for j in range(-5, 6)])
        keep = (a > 0) & (b >= 0) & (a + b < 0.9999)
        a, b = a[keep], b[keep]
        ll = garch_loglik(e, s2 * (1 - a - b), a, b)
        i = np.argmax(ll)
        if ll[i] > best[0]:
            best = ll[i], a[i], b[i]
        centre, width = np.array([best[1], best[2]]), width / 3
    return s2 * (1 - best[1] - best[2]), best[1], best[2]

def correlogram(position, values, n, title):
    k = np.arange(1, len(values))
    plt.subplot(*position); plt.bar(k, values[1:], color=BLUE, width=0.5)
    for s in (1, -1):
        plt.plot(k, np.full(len(k), s * 1.96 / np.sqrt(n)), '--', color=GRAY)
    plt.title(title)

x, y = column('var2.csv', 1), column('var2.csv', 2)
X = np.array([np.ones(499), x[:-1], y[:-1]]).T
rows = np.array([ols(X, x[1:]), ols(X, y[1:])])
c, A = rows[:, 0], rows[:, 1:]
state, future = np.array([x[-1], y[-1]]), []
for h in range(15):
    state = c + A @ state
    future.append(state)
future = np.array(future)
past, ahead = np.arange(440, 500), np.arange(500, 515)
plt.figure(figsize=(9, 4.5)); plt.plot(past, x[440:], color=BLUE, label='x'); plt.plot(past, y[440:], color=ORANGE, label='y')
plt.plot(ahead, future[:, 0], '--', color=BLUE, linewidth=2.5); plt.plot(ahead, future[:, 1], '--', color=ORANGE, linewidth=2.5); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The matrix, also in `Decimal64`.

```python
for i in range(2):
    print(f'c = {c[i]:5.2f}   A[{i}] = {A[i, 0]:6.3f} {A[i, 1]:6.3f}')
```

```text
c =  1.06   A[0] =  0.591  0.008
c =  0.46   A[1] =  0.409  0.504
```

## Check

Granger: error variance of each series with and without the other.

```python
def alone(s):
    X1 = np.array([np.ones(499), s[:-1]]).T
    return np.mean((s[1:] - X1 @ ols(X1, s[1:])) ** 2)

e = np.array([x[1:], y[1:]]).T - X @ rows.T
both = np.mean(e * e, axis=0)
print(f'x: alone {alone(x):.3f}, with y {both[0]:.3f}')
print(f'y: alone {alone(y):.3f}, with x {both[1]:.3f}')
check(alone(y) / both[1] > 1.1 and alone(x) / both[0] < 1.02, 'x helps y, y does not help x')
```

```text
x: alone 1.014, with y 1.014
y: alone 1.311, with x 1.080
```

### Answer

One regression for each series on the past of both. The fit recovers $A\approx\begin{pmatrix}0.59&0.01\\0.41&0.50\end{pmatrix}$. Adding $x$ cuts the error variance of $y$ from 1.31 to about 1.08; adding $y$ does nothing for $x$.

## Limits

The series must be stationary, or cointegration has to be modelled. Coefficients multiply fast: five series with four lags already mean 100. Correlated errors make it unclear which shock moved first.

## Exercises

1. How many coefficients, intercepts included, for $k=4$, $p=2$?
2. Can $y$ Granger-cause $x$ only because both follow a third series?

### Solutions

1. $4^2\cdot2+4=36$.
2. Yes, if the third series reaches $y$ first.

## Summary

- One regression per series on the past of all.
- "Granger causes" means "helps forecast".
