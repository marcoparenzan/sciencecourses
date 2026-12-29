# 15.1 e^x: the quantity that grows at its own rate

**Question.** Money grows at 100 % a year, credited more and more often. What is the limit after one year?

**You need:** 14.2. **You get:** the number $e$ and the function $e^x$.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
```

```python
t = np.linspace(0, 1, 101)
plt.figure(figsize=(7, 4.5))
for n, color in ((1, GRAY), (4, ORANGE), (100, BLUE)):
    plt.plot(t, (1 + 1.0 / n) ** np.floor(t * n + 1e-9), color=color, linewidth=2, label=f'{n} times a year')
plt.plot(t, np.exp(t), '--', color=BLACK, label='e^t')
plt.xlabel('years'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$n$ small steps of size $x/n$:

$$e^x = \lim_{n\to\infty}\Big(1 + \frac{x}{n}\Big)^n \tag{1}$$

The result satisfies

$$\frac{d}{dx}e^x = e^x, \qquad e^0 = 1, \qquad e^{a+b} = e^a e^b \tag{2}$$

The first two determine the function.

## Compute

```python
for n in (1, 12, 365, 1_000_000):
    print(f'n = {n:7d}: {(1 + 1.0 / n) ** n:.6f}')
print(f'e = {np.e:.6f}')
```

```text
n =       1: 2.000000
n =      12: 2.613035
n =     365: 2.714567
n = 1000000: 2.718280
e = 2.718282
```

## Check

```python
check(abs((1 + 1e-6) ** 1e6 - np.e) < 1e-5, 'limit')
check(abs((np.exp(1 + 1e-6) - np.exp(1)) / 1e-6 - np.exp(1)) < 1e-4, 'its own derivative')
print('e = 2.71828...')
```

```text
e = 2.71828...
```

### Answer

$e \approx 2.71828$.

## Limits

The limit converges slowly: with $n = 10^6$ only about five digits are right.

## Exercises

1. Which function solves $y' = 3y$, $y(0) = 2$?
2. $e^{\ln 5}$?

### Solutions

1. $2e^{3x}$.
2. 5.

## Summary

- $e^x$ is growth at a rate equal to the size.
