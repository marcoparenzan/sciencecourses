# 8.9 Cointegration: walks that stay together

**Question.** Two prices both wander. Are they tied to each other, or do they only look alike?

**You need:** 8.6, 3.4. **You get:** a test for a real tie between two trending series.

## The idea

Regressing one random walk on another finds relations that do not exist (8.6). Differencing cures that and throws away the **level** relation, which is sometimes the point.

Two series with a unit root are **cointegrated** (Engle and Granger, 1987) when a combination of them has none:

$$y_t - a - b\,x_t = u_t, \qquad u_t \text{ stationary} \tag{1}$$

The two wander anywhere, but not apart. The test has two steps:

1. estimate $a$, $b$ by least squares;
2. run an augmented Dickey-Fuller test (3.4) on the residuals $\hat u_t$.

Least squares chose the line that makes $\hat u$ look as stationary as possible, so the usual critical values are too generous. For two series they are **$-3.04$, $-3.34$, $-3.90$** at 10, 5 and 1 %.

## The picture

**Simulated**: $y = 5 + 0.8x + u$ with $u$ an AR(1); $z$ is a walk of its own.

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

def ols(X, y):
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ beta
    errors = np.sqrt(e @ e / (len(y) - X.shape[1]) * np.diag(np.linalg.inv(X.T @ X)))
    return beta, errors, e

def adf(y):
    """The augmented Dickey-Fuller statistic with a constant and floor((n - 1)^(1/3)) lagged differences."""
    k = int(np.floor((len(y) - 1) ** (1 / 3) + 1e-9))
    d = np.diff(y)
    X = np.array([[1.0, y[t]] + [d[t - i] for i in range(1, k + 1)] for t in range(k, len(d))])
    beta, errors, e = ols(X, d[k:])
    return beta[1] / errors[1]

x, y, z = column('pair.csv', 1), column('pair.csv', 2), column('pair.csv', 3)
t = np.arange(len(x))
plt.figure(figsize=(9, 4)); plt.plot(t, x, color=GRAY, linewidth=1.2); plt.plot(t, y, color=BLUE, linewidth=1.2); plt.plot(t, z, color=ORANGE, linewidth=1.2); plt.title('x grey, y blue, z orange'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The two steps, for the pair $(y, x)$ and for the pair $(z, x)$.

```python
residuals = []
for name, series in (('y on x', y), ('z on x', z)):
    beta, _, u = ols(np.array([np.ones(len(x)), x]).T, series)
    residuals.append(u)
    print(f'{name}: slope {beta[1]:.3f}, ADF of the residuals {adf(u):.2f} (5 % value -3.34)')
plt.figure(figsize=(9, 5))
plt.subplot(2, 1, 1); plt.plot(t, residuals[0], color=BLUE, linewidth=1); plt.title('residuals of y on x')
plt.subplot(2, 1, 2); plt.plot(t, residuals[1], color=ORANGE, linewidth=1); plt.title('residuals of z on x'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
y on x: slope 0.815, ADF of the residuals -5.36 (5 % value -3.34)
z on x: slope 0.099, ADF of the residuals -2.47 (5 % value -3.34)
```

## Check

How often would two **independent** walks pass, with the right critical value and with the usual one?

```python
rng = np.random.default_rng(9)
right, wrong, trials = 0, 0, 500
for i in range(trials):
    a, b = np.cumsum(rng.normal(size=200)), np.cumsum(rng.normal(size=200))
    s = adf(ols(np.array([np.ones(200), b]).T, a)[2])
    right += s < -3.34
    wrong += s < -2.86
print(f'independent walks called cointegrated: {100 * right / trials:.0f} % at -3.34, {100 * wrong / trials:.0f} % at -2.86')
check(right < wrong and right / trials < 0.1, 'the right value keeps false findings near 5 %')
```

```text
independent walks called cointegrated: 4 % at -3.34, 15 % at -2.86
```

### Answer

The test separates them. For $y$ on $x$ the residuals give an ADF of $-5.36$, well beyond $-3.34$: **cointegrated**, with slope 0.815 against 0.8 in the recipe. For the independent walk $z$ it is $-2.47$: no tie. The stricter value matters: on 500 pairs of independent walks it calls 4 % cointegrated, the usual $-2.86$ calls 15 %.

## Limits

The test has little power when the gap returns slowly or the sample is short. It needs each series to have one unit root. With three or more series there can be several ties, and Johansen's method is used: it is not in this library.

## Exercises

1. Would the price of the same good in two nearby shops be cointegrated?
2. Is the result the same if $x$ is regressed on $y$?

### Solutions

1. Usually yes: a large difference would send buyers to one of them.
2. No: least squares in the other direction gives another line, and in short samples the conclusion can differ.

## Summary

- Cointegration: a stationary combination of two walks.
- Test the residuals with stricter critical values.
