# 10.8 Deciding with a forecast: the cost of being wrong

**Question.** How many spare parts should be on the shelf tomorrow morning?

**You need:** 10.5, 10.6. **You get:** which quantile to act on.

## The idea

Not the forecast: the **quantile** that balances the two mistakes. If a missing unit costs $c_u$ and an unused one costs $c_o$, the expected cost is smallest when stocking $q$ with

$$P(\text{demand}\le q) = \frac{c_u}{c_u + c_o} \tag{1}$$

This is the **newsvendor** rule (Edgeworth, 1888; Arrow and others, 1951), and (1) is the pinball loss of 10.5 in money.

The forecast supplies the distribution; the business supplies the costs. The decision changes when the costs change, with the same forecast. This closes the circle of 1.9: why, what, how.

## The picture

Average daily cost of each stock level: a missing part costs 90, an unused one 10.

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

def seasonal_naive(train, m, horizon):
    return np.array([train[len(train) - m + h % m] for h in range(horizon)])

def seasonal_errors(y, m, horizon, start):
    """Errors of the seasonal naive forecast from rolling origins: one row per origin, one column per horizon."""
    return np.array([y[t:t + horizon] - seasonal_naive(y[:t], m, horizon) for t in range(start, len(y) - horizon + 1)])

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def fit_ar1(y):
    X = np.array([np.ones(len(y) - 1), y[:-1]]).T
    c, phi = ols(X, y[1:])
    return c, phi, y[1:] - X @ np.array([c, phi])

def pinball(actual, q, p):
    e = actual - q
    return np.mean(np.maximum(p * e, (p - 1) * e))

y = column('demand.csv', 1)

def cost(q, under, over):
    return np.mean(under * np.maximum(0, y - q) + over * np.maximum(0, q - y))

levels = np.arange(9)
plt.figure(figsize=(9, 4.2)); plt.bar(levels, np.array([cost(q, 90, 10) for q in levels]), color=BLUE, width=0.6); plt.xlabel('units in stock'); plt.ylabel('average cost per day')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Three cost structures. Money in `Decimal128`.

```python
for under, over in ((90, 10), (10, 10), (10, 40)):
    totals = [cost(q, under, over) * 200 for q in range(15)]
    best = int(np.argmin(np.array(totals)))
    print(f'missing {under:3}, unused {over:3}: service level {100 * under / (under + over):.0f} %, stock {best}, cost over 200 days {totals[best]:.0f}')
```

```text
missing  90, unused  10: service level 90 %, stock 3, cost over 200 days 4200
missing  10, unused  10: service level 50 %, stock 2, cost over 200 days 1940
missing  10, unused  40: service level 20 %, stock 0, cost over 200 days 3200
```

## Check

The search agrees with the quantile rule (1): the smallest stock whose share of days covered reaches the ratio.

```python
for under, over in ((90, 10), (10, 10), (10, 40)):
    rule = [q for q in range(15) if np.mean(y <= q) >= under / (under + over)][0]
    search = int(np.argmin(np.array([cost(q, under, over) for q in range(15)])))
    print(f'ratio {under / (under + over):.1f}: rule {rule}, search {search}')
    check(abs(cost(rule, under, over) - cost(search, under, over)) < 1e-9, 'same cost')
```

```text
ratio 0.9: rule 3, search 3
ratio 0.5: rule 2, search 2
ratio 0.2: rule 0, search 0
```

### Answer

It depends on the costs, not only on the forecast. When a missing part costs nine times an unused one, stock 3 (the 90 % quantile); with equal costs, 2; when unused parts are the expensive mistake, none. The search over costs and the quantile rule agree.

## Limits

One day at a time, no delivery delay, no carry-over: real stock control adds all three. The costs are often the least known numbers in the calculation, and the most important.

## Exercises

1. Which stock if both costs are equal?
2. What changes if unused parts can be sold the next day?

### Solutions

1. The median.
2. The cost of an unused part falls, so the stock goes up.

## Summary

- Act on a quantile, chosen by the costs.
- The forecast is a means to a decision.
