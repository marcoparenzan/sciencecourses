# 1.4 Chance in time: white noise and random walk

**Question.** What is the difference between noise that stays put and noise that wanders away?

**You need:** 1.1. **You get:** stationarity and the two reference processes.

## The idea

**White noise** $e_t$: mean zero, the same variance $\sigma^2$ at all times, no correlation between different times. Nothing in its past helps.

A **random walk** adds the shocks up:

$$y_t = y_{t-1} + e_t = \sum_{s=1}^{t} e_s \qquad (y_0 = 0) \tag{1}$$

The shocks are uncorrelated, so their variances add:

$$\mathrm{Var}(y_t) = \sum_{s=1}^{t} \mathrm{Var}(e_s) = t\,\sigma^2 \tag{2}$$

The spread grows without limit, as $\sqrt t$. A process is **(weakly) stationary** if its mean and variance do not depend on $t$ and $\mathrm{Cov}(y_t, y_{t+k})$ depends only on the lag $k$. White noise is stationary; the random walk is not. Its **differences** $y_t - y_{t-1} = e_t$ are.

## The picture

100 **simulated** series of 200 shocks with $\sigma=1$, and their running sums.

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

noise = np.array([column('shocks.csv', i) for i in range(100)])
walks = np.cumsum(noise, axis=1)
time = np.arange(1, 201)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(time, noise[0], color=GRAY, linewidth=1); plt.title('one white noise')
plt.subplot(2, 1, 2)
for walk in walks[:30]:
    plt.plot(time, walk, color=BLUE, linewidth=0.6)
plt.plot(time, 2 * np.sqrt(time), color=ORANGE, linewidth=2, label='plus and minus 2 sqrt(t)')
plt.plot(time, -2 * np.sqrt(time), color=ORANGE, linewidth=2)
plt.title('30 random walks'); plt.xlabel('t'); plt.legend(loc='upper left')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Equation (2) is about many possible histories at one instant. Here we have 100 of them.

```python
for t in (10, 50, 100, 200):
    print(f't = {t:3}: variance over the 100 walks {walks[:, t - 1].var():6.1f}   (theory {t})')
```

```text
t =  10: variance over the 100 walks    8.8   (theory 10)
t =  50: variance over the 100 walks   52.2   (theory 50)
t = 100: variance over the 100 walks  106.5   (theory 100)
t = 200: variance over the 100 walks  255.8   (theory 200)
```

The **Ljung-Box** test asks whether the first $h$ autocorrelations are, together, compatible with zero. A small p-value says they are not.

```python
def ljung_box(v, h=10):
    c = v - v.mean()
    n = len(v)
    return n * (n + 2) * sum((np.sum(c[k:] * c[:-k]) / np.sum(c * c)) ** 2 / (n - k) for k in range(1, h + 1))

# The 5 % limit of a chi-squared with 10 degrees of freedom is 18.3.
for name, v in (('noise', noise[0]), ('walk', walks[0]), ('differences', np.diff(walks[0]))):
    print(f'{name:<12} Q = {ljung_box(v):8.1f}   (white noise: below 18.3 in 95 cases of 100)')
```

```text
noise        Q =      9.3   (white noise: below 18.3 in 95 cases of 100)
walk         Q =   1470.3   (white noise: below 18.3 in 95 cases of 100)
differences  Q =     10.4   (white noise: below 18.3 in 95 cases of 100)
```

## Check

Differencing a walk must give the shocks back.

```python
gap = np.max(np.abs(np.diff(walks[0]) - noise[0][1:]))
print(f'largest gap: {gap:.1e}')
check(gap < 1e-12, 'differences are the shocks')
```

```text
largest gap: 1.6e-15
```

### Answer

White noise keeps the same spread at all times; the walk's variance grows with $t$. The 100 histories give 8.8, 52.2, 106.5 and 255.8 where theory says 10, 50, 100 and 200: a variance estimated from 100 values easily misses by 15 % and now and then by more. Ljung-Box accepts the noise ($p=0.51$), rejects the walk, and accepts the walk's differences.

## Limits

With one series and no other histories, a short random walk and a stationary series with long memory look alike. Tests of stationarity (lesson 3.4) help and can be wrong.

## Exercises

1. What is the best forecast of a random walk $h$ steps ahead, and how wide is its spread?
2. Add a constant $d$ to every shock. What are the mean and variance of $y_t$?

### Solutions

1. The last value $y_T$: the future shocks have mean zero. The variance of the error is $h\sigma^2$, so the spread grows as $\sqrt h$.
2. A **walk with drift**: $\mathrm E[y_t] = td$, variance still $t\sigma^2$.

## Summary

- White noise has no memory; a random walk forgets nothing.
- $\mathrm{Var}(y_t) = t\sigma^2$ for the walk.
- Differencing turns a walk into noise.
