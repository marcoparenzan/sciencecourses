# 1.3 Trend, season, noise: adding or multiplying

**Question.** The yearly swing grows as the level grows. What is the right way to split such a series?

**You need:** 1.2, the logarithm. **You get:** additive and multiplicative models.

## The idea

A **trend** $T_t$ is the slow movement of the level. A **season** $S_t$ is a pattern that repeats with a **known, fixed** period $m$. A **cycle** is a rise and fall with no fixed period. The **noise** $R_t$ is what has no pattern left.

Two ways to combine them:

$$\text{additive: } y_t = T_t + S_t + R_t \qquad\qquad \text{multiplicative: } y_t = T_t \cdot S_t \cdot R_t \tag{1}$$

In the additive model a summer is "30 units more". In the multiplicative one it is "25 % more", so the swing grows with the level. For positive values the logarithm turns the second into the first:

$$\log y_t = \log T_t + \log S_t + \log R_t \tag{2}$$

## The picture

Ten years of **simulated** monthly values, as they are and on a logarithmic scale.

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

y = column('monthly.csv', 1)
month = np.arange(len(y))
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(month, y, color=BLUE); plt.title('y')
plt.subplot(2, 1, 2); plt.plot(month, np.log(y), color=PURPLE); plt.title('log y'); plt.xlabel('month')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Measure the swing of each year as highest minus lowest value.

```python
def yearly_swing(v):
    years = v.reshape(-1, 12)
    return years.max(axis=1) - years.min(axis=1)

for dtype in (np.float32, np.float64):
    raw = column('monthly.csv', 1, dtype)
    a, b = yearly_swing(raw), yearly_swing(np.log(raw))
    print(f'{raw.dtype.name:<9} swing, last year / first: raw {a[-1] / a[0]:.2f}, log {b[-1] / b[0]:.2f}')
```

```text
float32   swing, last year / first: raw 3.28, log 1.08
float64   swing, last year / first: raw 3.28, log 1.08
```

## Check

The trend was built as a rise of 1 % a month. On the logarithm that is a straight line with slope $\log 1.01$: the average yearly step of $\log y$ must be close to $12\log 1.01$.

```python
yearly = np.log(y).reshape(-1, 12).mean(axis=1)
step = (yearly[-1] - yearly[0]) / (len(yearly) - 1)
print(f'average yearly step of log y: {step:.4f}; 12 log 1.01 = {12 * np.log(1.01):.4f}')
check(abs(step - 12 * np.log(1.01)) < 0.005, 'the trend is recovered')
```

```text
average yearly step of log y: 0.1189; 12 log 1.01 = 0.1194
```

### Answer

Multiplicatively, or by taking the logarithm first. On the raw values the swing of the last year is 3.28 times that of the first; on the logarithm it is 1.08 times, practically constant, and an additive split then makes sense. Here the answer does not depend on the number type.

## Limits

The logarithm needs positive values. Zeros and negative values ask for another transform (lesson 1.12) or for a model with multiplicative parts (4.7).

## Exercises

1. A model $y_t = T_t\,S_t + R_t$ has a season in percent and noise in units. Does the logarithm make it additive?
2. A forecast made on $\log y$ is turned back with the exponential. Is it the mean of $y$ or the median?

### Solutions

1. No: $\log(T_tS_t + R_t)$ does not split into a sum.
2. If the errors of $\log y$ are symmetric, $\exp$ of the forecast is the **median** of $y$. The mean is larger: lesson 1.7.

## Summary

- Constant swing: add. Swing proportional to the level: multiply, or take the logarithm and add.
- A season has a fixed period; a cycle does not.
