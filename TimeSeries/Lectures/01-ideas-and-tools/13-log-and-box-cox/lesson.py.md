# 1.13 Transforms: logarithm and Box-Cox

**Question.** The season grows with the level. Must every method cope with that?

**You need:** 1.3. **You get:** making the swings comparable.

## The idea

Change the scale first. The **logarithm** turns multiplication into addition: $y = T\cdot S\cdot N$ becomes $\ln y = \ln T+\ln S+\ln N$. The family of **Box and Cox** (1964) goes from no change to the logarithm:

$$z = \begin{cases}(y^\lambda - 1)/\lambda & \lambda\ne0\\ \ln y & \lambda = 0\end{cases} \tag{1}$$

Guerrero (1993) chooses $\lambda$ so that the spread within a season is proportional to the level in the same way everywhere.

Forecast $z$, then go back with the inverse. The back-transformed forecast is the **median**, not the mean; intervals transform correctly, end by end.

## The picture

The **simulated** multiplicative series of 1.3 and its logarithm.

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

def texts(file, index):
    with open(file) as f:
        return [line.split(',')[index] for line in f.read().split()[1:]]

y, t = column('monthly.csv', 1), np.arange(120)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t, y, color=BLUE); plt.title('original')
plt.subplot(2, 1, 2); plt.plot(t, np.log(y), color=ORANGE); plt.title('logarithm'); plt.xlabel('month')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The spread within each year, first year against last, and the λ of Guerrero.

```python
z = np.log(y)
print(f'original: sd of year 1 = {y[:12].std(ddof=1):.1f}, of year 10 = {y[108:].std(ddof=1):.1f}')
print(f'log:      sd of year 1 = {z[:12].std(ddof=1):.3f}, of year 10 = {z[108:].std(ddof=1):.3f}')
years = y.reshape(10, 12)

def spread(lam):
    ratios = years.std(axis=1, ddof=1) / years.mean(axis=1) ** (1 - lam)
    return ratios.std(ddof=1) / ratios.mean()

grid = -1 + np.arange(3001) / 1000
print(f'Guerrero lambda: {grid[np.argmin(np.array([spread(v) for v in grid]))]:.2f}')
```

```text
original: sd of year 1 = 16.8, of year 10 = 53.7
log:      sd of year 1 = 0.163, of year 10 = 0.175
Guerrero lambda: -0.04
```

## Check

The inverse returns the data.

```python
back = np.exp(np.log(y))
check(np.allclose(back, y), 'round trip')
print('round trip ok')
```

```text
round trip ok
```

### Answer

No: change the scale. The spread within a year grows from 16.8 to 53.7, while on the logarithm it stays at 0.163 to 0.175. Guerrero\'s method chooses λ = −0.04, practically the logarithm, which is how the data were built.

## Limits

Only for positive data. With zeros, shift or use another model. A transform chosen to make one series look tidy may not suit the next one.

## Exercises

1. Which λ leaves the data unchanged, apart from a shift?
2. Why is the back-transformed mean of $z$ not the mean of $y$?

### Solutions

1. λ = 1.
2. The transform is not linear: the mean of the logarithm is the logarithm of the geometric mean.

## Summary

- Log when swings scale with level.
- Box-Cox, with λ chosen from the data.
