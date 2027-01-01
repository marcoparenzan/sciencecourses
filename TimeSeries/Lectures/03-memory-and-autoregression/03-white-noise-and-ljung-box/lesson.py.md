# 3.3 White noise and the Ljung-Box test

**Question.** Is there anything left to model in what remains?

**You need:** 3.2. **You get:** one test for many lags at once.

## The idea

After a model, the **residuals** should be white noise: whatever structure they still have is information the model missed.

Looking at 20 separate bars invites mistakes: about one in twenty leaves the band by chance. The **Ljung-Box** statistic judges them together:

$$Q = n(n+2)\sum_{k=1}^{h}\frac{r_k^2}{n-k} \tag{1}$$

If the series is white noise, $Q$ follows approximately a $\chi^2$ distribution with $h$ degrees of freedom. When the $r_k$ come from the residuals of a model with $p$ fitted parameters, the degrees of freedom are $h-p$.

The **p-value** is the probability of a $Q$ at least this large if there were no memory. Small means: memory is there. Large does not prove there is none.

## The picture

Residuals of two models of a **simulated** AR(2): an AR(1), which is too small, and an AR(2).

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

y = column('ar2.csv', 1)

def residuals(v, p):
    c = v - v.mean()
    r = acf(v, p)
    phi = np.linalg.solve(np.array([[r[abs(i - j)] for j in range(p)] for i in range(p)]), r[1:])
    return np.array([c[t] - phi @ c[t - p:t][::-1] for t in range(p, len(v))])

lags = np.arange(1, 21)
plt.figure(figsize=(9, 6))
for i, (p, color) in enumerate(((1, ORANGE), (2, BLUE))):
    plt.subplot(2, 1, i + 1); plt.bar(lags, acf(residuals(y, p), 20)[1:], width=0.4, color=color); plt.title(f'residuals of AR({p})'); plt.ylim(-0.4, 0.4)
plt.xlabel('lag')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
# 5 % limits of chi-squared: 31.4 (20 df), 30.1 (19 df), 28.9 (18 df).
for name, v, limit in (('noise', column('noise.csv', 1), 31.4), ('the series', y, 31.4),
                       ('residuals AR(1)', residuals(y, 1), 30.1), ('residuals AR(2)', residuals(y, 2), 28.9)):
    print(f'{name:<18} Q = {ljung_box(v, 20):7.1f}  (5 % limit {limit})')
```

```text
noise              Q =    10.8  (5 % limit 31.4)
the series         Q =   547.9  (5 % limit 31.4)
residuals AR(1)    Q =   152.0  (5 % limit 30.1)
residuals AR(2)    Q =     9.0  (5 % limit 28.9)
```

## Check

Equation (1) by hand.

```python
n = len(y)
by_hand = n * (n + 2) * sum(acf(y, k)[k] ** 2 / (n - k) for k in range(1, 21))
check(abs(by_hand - ljung_box(y, 20)) < 1e-9, 'same Q')
print(f'Q = {by_hand:.1f}')
```

```text
Q = 547.9
```

### Answer

The test says. The series itself has $Q = 547.9$: plenty of memory. After an AR(1), $Q = 152.0$: still plenty. After an AR(2), $Q = 9.0$ with $p = 0.96$: nothing left that this test can see.

## Limits

The test looks at straight-line memory only. Residuals can pass it and still have changing variance (8.1).

## Exercises

1. With $n$ very large, what happens to the p-value for a tiny $r_1 = 0.02$?
2. Why subtract $p$ from the degrees of freedom?

### Solutions

1. It becomes small: with enough data even a useless correlation is "significant".
2. Fitting makes the residual correlations smaller than those of true noise would be.

## Summary

- Good residuals look like white noise.
- Ljung-Box judges many lags at once.
