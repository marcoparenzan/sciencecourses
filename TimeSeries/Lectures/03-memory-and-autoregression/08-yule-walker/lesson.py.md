# 3.8 Yule-Walker and Levinson-Durbin

**Question.** Can the model be read off the correlogram?

**You need:** 3.7. **You get:** how the coefficients follow from the autocorrelations.

## The idea

Multiply the AR equation by $y_{t-k}-\mu$ and take expectations. The shock is uncorrelated with the past, so for $k=1..p$:

$$r_k = \varphi_1 r_{k-1} + \varphi_2 r_{k-2} + \dots + \varphi_p r_{k-p}, \qquad r_{-j}=r_j \tag{1}$$

These are the **Yule-Walker equations**: $p$ linear equations, $\Gamma\varphi=\gamma$. The matrix $\Gamma$ is **Toeplitz**, constant along each diagonal.

**Levinson-Durbin** uses that shape. It builds the order $k$ solution from order $k-1$ in $O(k)$ operations, $O(p^2)$ in all instead of $O(p^3)$. The new coefficient at each step, $\kappa_k$, lies between $-1$ and $1$, and the noise variance shrinks:

$$v_k = v_{k-1}(1-\kappa_k^2) \tag{2}$$

With the divisor $n$ of lesson 3.2 the estimated model is **always stationary**.

## The picture

Equation (2): the noise variance left after each order, on the **simulated** AR(2).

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
c = y - y.mean()
gamma = np.array([np.sum(c[k:] * c[:len(c) - k]) / len(c) for k in range(9)])

def yule_walker(p):
    m = np.array([[gamma[abs(i - j)] for j in range(p)] for i in range(p)])
    phi = np.linalg.solve(m, gamma[1:p + 1])
    return phi, gamma[0] - phi @ gamma[1:p + 1]

orders = np.arange(1, 9)
left = np.array([yule_walker(int(p))[1] for p in orders])
plt.figure(figsize=(9, 4.2)); plt.plot(orders, left, 'o-', color=BLUE); plt.xlabel('order p'); plt.ylabel('noise variance left')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The recursion, written generically.

```python
previous = gamma[0]
for p in range(1, 5):
    phi, v = yule_walker(p)
    print(f'order {p}: kappa = {phi[-1]:6.3f}  variance {v:.3f}')
```

```text
order 1: kappa =  0.787  variance 1.381
order 2: kappa = -0.440  variance 1.113
order 3: kappa =  0.015  variance 1.113
order 4: kappa = -0.028  variance 1.112
```

## Check

The recursion and the direct solution of (1) must agree.

```python
def levinson(g, p):
    phi, v = np.zeros(0), g[0]
    for k in range(1, p + 1):
        kappa = (g[k] - phi @ g[k - 1:0:-1]) / v if k > 1 else g[1] / v
        phi = np.concatenate((phi - kappa * phi[::-1], [kappa]))
        v *= 1 - kappa * kappa
    return phi

check(np.allclose(levinson(gamma, 4), yule_walker(4)[0]), 'same coefficients')
print('checked')
```

```text
checked
```

### Answer

Yes. The equations turn the autocorrelations into coefficients. The partial values are 0.787, $-0.440$, then about zero, and the noise variance stops falling at 1.11 after order 2.

## Limits

Yule-Walker is quick and safe but not the most accurate estimate when the roots are close to the unit circle; maximum likelihood does better (7.6).

## Exercises

1. For AR(1), what is $\varphi_1$?
2. If $\kappa_k = 0$, what does the order $k$ model look like?

### Solutions

1. $r_1$.
2. Like the order $k-1$ model: nothing is added.

## Summary

- Autocorrelations determine the AR coefficients.
- Levinson-Durbin solves the equations order by order.
