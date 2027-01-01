# 1.5 Correlation: together, late, or by accident

**Question.** Two series move alike. Does one say something about the other?

**You need:** 1.4. **You get:** correlation, cross-correlation by lag, and the spurious case.

## The idea

For pairs $(x_t, y_t)$ Pearson's correlation is

$$r = \frac{\sum (x_t-\bar x)(y_t-\bar y)}{\sqrt{\sum (x_t-\bar x)^2}\,\sqrt{\sum (y_t-\bar y)^2}} \in [-1, 1] \tag{1}$$

It is the cosine of the angle between the two centred series, seen as vectors. It measures **straight-line** association only.

In time there is one more question, **how late**. The cross-correlation at lag $k$ pairs $x_t$ with $y_{t+k}$:

$$r_{xy}(k) = \mathrm{corr}(x_t,\; y_{t+k}) \tag{2}$$

A peak at $k>0$ says that $x$ **leads** $y$ by $k$ steps: $x$ may help to forecast $y$.

Correlation is not cause: a third thing may drive both. In time series there is also a trap of its own. Two **independent** random walks often show a large $r$, because each wanders far from its mean and the two wanderings line up by chance. This is **spurious correlation**. The remedy is to correlate the **changes**.

## The picture

**Simulated** data: $y$ follows $x$ five steps later. Below it, 100 random walks built independently of one another, to be taken in 50 pairs.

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

t, x, y = (column('pairs.csv', i) for i in range(3))
walks = np.array([column('walks.csv', i) for i in range(100)])
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t[:60], x[:60], color=BLUE, label='x'); plt.plot(t[:60], y[:60], color=ORANGE, label='y'); plt.legend(loc='upper right')
plt.subplot(2, 1, 2)
for walk in walks[:20]:
    plt.plot(t, walk, color=GRAY, linewidth=0.6)
plt.title('20 of the walks'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

First at lag 0 and at every lag from $-10$ to $10$.

```python
def pearson(u, v):
    cu, cv = u - u.mean(), v - v.mean()
    return np.sum(cu * cv) / (np.sqrt(np.sum(cu * cu)) * np.sqrt(np.sum(cv * cv)))

def lagged(u, v, k):
    n = len(u) - abs(k)
    return pearson(u[max(-k, 0):][:n], v[max(k, 0):][:n])

lags = np.arange(-10, 11)
ccf = np.array([lagged(x, y, int(k)) for k in lags])
best = int(lags[np.argmax(ccf)])
print(f'x and y at lag 0: {lagged(x, y, 0):.3f}; largest at lag {best}: {lagged(x, y, best):.3f}')
plt.figure(figsize=(9, 4.2)); plt.bar(lags, ccf, width=0.4, color=BLUE); plt.xlabel('lag k'); plt.ylabel('corr(x_t, y_{t+k})')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
x and y at lag 0: 0.035; largest at lag 5: 0.893
```

Now 50 pairs of walks that have nothing to do with each other: the correlation of each pair, of the walks as they are and of their changes.

```python
levels = np.array([pearson(walks[2 * i], walks[2 * i + 1]) for i in range(50)])
changes = np.array([pearson(np.diff(walks[2 * i]), np.diff(walks[2 * i + 1])) for i in range(50)])
print(f'walks:   |r| > 0.5 in {np.sum(np.abs(levels) > 0.5)} of 50 pairs, largest {np.abs(levels).max():.3f}')
print(f'changes: |r| > 0.5 in {np.sum(np.abs(changes) > 0.5)} of 50 pairs, largest {np.abs(changes).max():.3f}')
plt.figure(figsize=(9, 4.2))
plt.plot(np.arange(50), levels, 'o', color=ORANGE, label='walks'); plt.plot(np.arange(50), changes, 'o', color=BLUE, label='changes')
plt.xlabel('pair'); plt.ylabel('r'); plt.ylim(-1, 1); plt.legend(loc='lower right')
plt.show()
```

![Figure 3](lesson.py_images/cell-008-1.png)

```text
walks:   |r| > 0.5 in 19 of 50 pairs, largest 0.906
changes: |r| > 0.5 in 0 of 50 pairs, largest 0.123
```

## Check

Equation (1) as a cosine, and the same generic method in decimal numbers.

```python
check(abs(pearson(x, y) - np.corrcoef(x, y)[0, 1]) < 1e-12, 'same as NumPy')
print(f"first pair of walks: float64 {levels[0]:.6f}, float32 {pearson(walks[0].astype(np.float32), walks[1].astype(np.float32)):.6f}")
```

```text
first pair of walks: float64 0.359917, float32 0.359917
```

### Answer

It depends on what was correlated. $x$ and $y$ look unrelated at lag 0 ($r=0.035$) and strongly related at lag 5 ($r=0.893$): $x$ leads. The walks have **no** relation at all, yet 19 pairs out of 50 show $|r|>0.5$, one of them 0.906. On their changes no pair goes beyond 0.123.

## Limits

Equation (1) misses curved relations: $y = x^2$ with $x$ symmetric around zero gives $r=0$. With many lags and many series, some large values appear by chance.

## Exercises

1. What happens to $r$ if $x$ is measured in other units, $x' = 3x + 10$?
2. Two series both rise steadily. What do you expect from their $r$, and what do you do?

### Solutions

1. Nothing: centring removes the 10, and the 3 cancels between top and bottom.
2. Close to 1, whatever their relation. Correlate the changes, or the remainders after removing the trend.

## Summary

- $r$ is a cosine: straight-line association, free of units.
- Cross-correlation by lag says who leads.
- Correlate changes, not wandering levels.
