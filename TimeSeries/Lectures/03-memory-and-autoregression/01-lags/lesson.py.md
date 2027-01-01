# 3.1 Lags

**Question.** How do we look at the link between a value and the ones before it?

**You need:** 1.5. **You get:** the lag operator and the lag plot.

## The idea

The series **lagged** by $k$ is $y_{t-k}$: the same values, moved $k$ steps later. The **lag operator** $B$ writes it compactly:

$$B y_t = y_{t-1}, \qquad B^k y_t = y_{t-k} \tag{1}$$

Differences become polynomials in $B$: $\nabla y_t = (1-B)\,y_t$ and the seasonal difference is $(1-B^m)\,y_t$. Parts 3 and 7 write whole models this way.

The **lag plot** draws the points $(y_{t-k}, y_t)$. A cloud with a direction says that the value $k$ steps ago carries information about today; a round cloud says it does not, at least not along a straight line.

A practical warning: lagging shortens the data. With lag $k$ only $n-k$ pairs exist, and the first $k$ values have no partner.

## The picture

Lag 1 and lag 5 of a **simulated** AR series, and lag 1 of noise.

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

def acf(v, lags):
    c = v - v.mean()
    return np.array([np.sum(c[k:] * c[:len(c) - k]) / np.sum(c * c) for k in range(lags + 1)])

def ljung_box(v, h):
    r, n = acf(v, h)[1:], len(v)
    return n * (n + 2) * np.sum(r ** 2 / (n - np.arange(1, h + 1)))

def ols(x, y):
    return np.linalg.lstsq(x, y, rcond=None)[0]

def lagged(v, p):
    return np.array([np.concatenate(([1.0], v[t - p:t][::-1])) for t in range(p, len(v))]), v[p:]

y, e = column('ar2.csv', 1), column('noise.csv', 1)
plt.figure(figsize=(10, 4.2))
for i, (v, k, color, name) in enumerate(((y, 1, BLUE, 'AR, lag 1'), (y, 5, BLUE, 'AR, lag 5'), (e, 1, GRAY, 'noise, lag 1'))):
    plt.subplot(1, 3, i + 1); plt.plot(v[:-k], v[k:], 'o', color=color, markersize=3); plt.title(name)
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

A number for each cloud: the correlation of the pairs.

```python
for name, v, k in (('AR', y, 1), ('AR', y, 5), ('AR', y, 20), ('noise', e, 1)):
    print(f'{name:<6} lag {k}: {len(v) - k} pairs, r = {np.corrcoef(v[k:], v[:-k])[0, 1]:.3f}')
```

```text
AR     lag 1: 599 pairs, r = 0.787
AR     lag 5: 595 pairs, r = -0.088
AR     lag 20: 580 pairs, r = -0.073
noise  lag 1: 499 pairs, r = -0.019
```

## Check

The seasonal difference $(1-B^7)$ written out, against the library.

```python
diff = y[7:] - y[:-7]
check(len(diff) == len(y) - 7 and diff[0] == y[7] - y[0], '(1 - B^7) y')
print(f'{len(diff)} differences from {len(y)} values')
```

```text
593 differences from 600 values
```

### Answer

With the lag plot and the correlation of its pairs. For the AR series the cloud at lag 1 has a clear direction ($r = 0.787$); at lag 5 almost none ($-0.088$). Noise gives a round cloud at lag 1 ($-0.019$).

## Limits

A lag plot shows two instants at a time. A link through three values, or one that changes with the season, stays hidden.

## Exercises

1. Expand $(1-B)^2 y_t$.
2. Is $(1-B)(1-B^7)$ the same as $(1-B^7)(1-B)$?

### Solutions

1. $y_t - 2y_{t-1} + y_{t-2}$.
2. Yes: polynomials in $B$ commute.

## Summary

- $B$ moves a series one step back.
- The lag plot shows what a value says about a later one.
