# 4.8 The ETS family and model choice

**Question.** Which of all these smoothing methods should a series get?

**You need:** 4.6, 2.6. **You get:** estimating the parameters and choosing the form.

## The idea

The methods form a family, named by **E**rror, **T**rend and **S**eason: none, additive, damped, multiplicative. Each member has parameters to estimate and states to start.

Two steps: estimate the parameters of each member by least one-step squared error; then compare members. A richer member always fits better, so charge for parameters. With $n$ errors and $k$ parameters, the **Akaike criterion** for normal errors is

$$\mathrm{AIC} = n \ln\!\left(\frac{\mathrm{SSE}}{n}\right) + 2k \tag{1}$$

Smaller is better. It is a relative number, comparable only between models of the **same data**: a model of $\log y$ is not comparable with one of $y$.

Several parameters are searched together with the **Nelder-Mead** simplex, which moves a triangle downhill using values only.

## The picture

Four members fitted to the **simulated** multiplicative series.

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

def ses(y, alpha):
    level, fitted = y[0], np.array(y, dtype=float)
    for t in range(1, len(y)):
        fitted[t] = level
        level = level + alpha * (y[t] - level)
    return fitted, level

def holt(y, alpha, beta, phi=1.0):
    level, slope = y[0], y[1] - y[0]
    fitted = np.array(y, dtype=float)
    for t in range(1, len(y)):
        fitted[t] = level + phi * slope
        previous = level
        level = fitted[t] + alpha * (y[t] - fitted[t])
        slope = beta * (level - previous) + (1 - beta) * phi * slope
    return fitted, level, slope

def holt_path(level, slope, h, phi=1.0):
    return level + slope * np.cumsum(phi ** np.arange(1, h + 1))

def holt_winters(y, m, alpha, beta, gamma, h, multiplicative=False):
    first = y[:m].mean()
    slope = (y[m:2 * m].mean() - first) / m
    level = first + slope * (m - 1) / 2
    base = first + slope * (np.arange(m) - (m - 1) / 2)
    season = y[:m] / base if multiplicative else y[:m] - base
    fitted = np.array(y, dtype=float)
    for t in range(m, len(y)):
        s, expected = season[t % m], level + slope
        fitted[t] = expected * s if multiplicative else expected + s
        previous = level
        level = alpha * (y[t] / s if multiplicative else y[t] - s) + (1 - alpha) * expected
        slope = beta * (level - previous) + (1 - beta) * slope
        season[t % m] = gamma * (y[t] / expected if multiplicative else y[t] - expected) + (1 - gamma) * s
    steps = np.arange(1, h + 1)
    pattern = season[(len(y) + steps - 1) % m]
    forecast = (level + steps * slope) * pattern if multiplicative else level + steps * slope + pattern
    return fitted, forecast

def one_step_sse(v, kind, p):
    if np.any(p < 0) or np.any(p > 1):
        return float('inf')
    if kind == 0:
        return np.sum((v - ses(v, p[0])[0]) ** 2)
    if kind == 1:
        return np.sum((v - holt(v, p[0], p[1])[0]) ** 2)
    return np.sum((v - holt_winters(v, 12, p[0], p[1], p[2], 1, kind == 3)[0]) ** 2)

def best_grid(v, kind, k):
    grid = np.arange(21) / 20
    centre, width = np.full(k, 0.5), 0.5
    for _ in range(4):
        axes = [np.clip(centre[i] + width * np.linspace(-1, 1, 5), 0, 1) for i in range(k)]
        points = [[a] for a in axes[0]]
        for i in range(1, k):
            points = [p + [a] for p in points for a in axes[i]]
        centre = np.array(min(points, key=lambda p: one_step_sse(v, kind, np.array(p))))
        width /= 2
    return centre

names = ('level only', 'trend', 'additive season', 'multiplicative season')
count = (1, 2, 3, 3)
y = column('monthly.csv', 1)
aic = []
for i in range(4):
    p = best_grid(y, i, count[i])
    n = len(y) - 12
    aic.append(n * np.log(one_step_sse(y, i, p) / n) + 2 * count[i])
plt.figure(figsize=(9, 4.2)); plt.bar(np.arange(4), aic, width=0.5, color=BLUE); plt.xlabel('0 level, 1 trend, 2 additive, 3 multiplicative'); plt.ylabel('AIC')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The same choice for the series with an additive season.

```python
for file in ('monthly', 'season'):
    v = column(file + '.csv', 1)
    scores = []
    for i in range(4):
        p = best_grid(v, i, count[i])
        n = len(v) - 12
        scores.append(n * np.log(one_step_sse(v, i, p) / n) + 2 * count[i])
        print(f'{file:<8} {names[i]:<22} AIC {scores[-1]:7.0f}   parameters ' + ' '.join(f'{x:.2f}' for x in p))
    print(f'{file}: choose {names[int(np.argmin(scores))]}')
```

```text
monthly  level only             AIC     668   parameters 1.00
monthly  trend                  AIC     644   parameters 0.88 1.00
monthly  additive season        AIC     528   parameters 0.06 0.12 0.75
monthly  multiplicative season  AIC     467   parameters 0.06 0.19 0.19
monthly: choose multiplicative season
season   level only             AIC     607   parameters 1.00
season   trend                  AIC     595   parameters 0.84 1.00
season   additive season        AIC     333   parameters 0.06 0.03 0.22
season   multiplicative season  AIC     351   parameters 0.03 0.06 0.44
season: choose additive season
```

## Check

The choice must match how each series was built.

```python
def choose(v):
    return names[int(np.argmin([one_step_sse(v, i, best_grid(v, i, count[i])) * np.exp(2 * count[i] / (len(v) - 12)) for i in range(4)]))]

check(choose(column('monthly.csv', 1)) == 'multiplicative season', 'monthly')
check(choose(column('season.csv', 1)) == 'additive season', 'season')
print('checked')
```

```text
checked
```

### Answer

The one with the smallest penalised error. The multiplicative series gets the multiplicative season (AIC 467 against 528 for the additive), the additive series the additive one (333 against 350): both as they were built.

## Limits

Only four members here, with fixed starting states and without counting them in $k$; full ETS software estimates the start too and offers multiplicative errors. The two searches (simplex in C#, grid in Python) can stop at slightly different parameters.

## Exercises

1. Why can AIC not compare a model of $y$ with a model of $\log y$?
2. With very short series, which is the risk of the richest member?

### Solutions

1. The errors are measured on different scales.
2. It has enough parameters to follow the noise.

## Summary

- Estimate each member, then compare with a penalty for parameters.
- AIC compares only models of the same data.
