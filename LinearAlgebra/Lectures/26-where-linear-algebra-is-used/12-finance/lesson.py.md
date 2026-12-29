# 26.12 Finance

**Question.** How should money be split between two assets to make the risk as small as possible?

**You need:** 16.5, 16.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Risk of a portfolio | covariance matrix | quadratic form (16.3) |
| Least risk, or best return for a risk | covariance matrix | solve (5.3) |
| Common factors behind many prices | returns matrix | principal components (17.5) |
| Pricing without arbitrage | payoff matrix | column space (7.1) |

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
```

```python
S = np.array([[0.04, 0.006], [0.006, 0.09]])
w1 = np.linspace(0, 1, 101)
risk = np.array([np.sqrt(np.array([a, 1 - a]) @ S @ np.array([a, 1 - a])) for a in w1])
best = np.linalg.solve(S, np.array([1, 1]))
w = best / best.sum()
least = np.sqrt(w @ S @ w)
plt.figure(figsize=(7, 4.5))
plt.plot(w1, risk, color=BLUE, linewidth=2)
plt.plot([w[0]], [least], 'o', color=BLACK, markersize=9, label='least risk')
plt.xlabel('share in asset 1'); plt.ylabel('standard deviation'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With covariance $\Sigma$ the variance is $w^\mathsf{T}\Sigma w$. Minimising it with $\sum w = 1$ gives

$$w = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^\mathsf{T}\Sigma^{-1}\mathbf{1}} \tag{1}$$

## Compute

```python
print(f'shares {show(w, 4)}, standard deviation {num(least)}')
```

```text
shares [0.7119 0.2881], standard deviation 0.1738
```

## Check

```python
check(least <= risk.min() + 1e-9, 'no mix on the curve is safer')
check(least < 0.2, 'safer than either asset alone')
print('diversification')
```

```text
diversification
```

### Answer

About 71 % and 29 %: safer than holding either one alone.

## Limits

The numbers are invented for the example. Real covariances are estimated from past data and change; this is not investment advice.
