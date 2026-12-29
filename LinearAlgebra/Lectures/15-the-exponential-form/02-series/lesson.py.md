# 15.2 The series of the exponential

**Question.** How many terms of the series give $e^2$ to three decimals?

**You need:** 15.1. **You get:** the formula that also works for matrices.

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
def partial(x, n):
    s, term = 0, 1
    for k in range(n + 1):
        s = s + term
        term = term * x / (k + 1)
    return s

x = np.linspace(-3, 3, 121)
plt.figure(figsize=(7, 4.5))
for n, color in ((1, GRAY), (2, ORANGE), (4, '#1b9e5a')):
    plt.plot(x, partial(x, n), color=color, label=f'up to x^{n}')
plt.plot(x, np.exp(x), color=BLACK, linewidth=2, label='e^x')
plt.ylim(-3, 15); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The only power series with $f' = f$ and $f(0) = 1$:

$$e^x = \sum_{k=0}^\infty \frac{x^k}{k!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \cdots \tag{1}$$

It converges for every $x$, because $k!$ beats $x^k$.

## Compute

```python
needed = 0
while abs(partial(2, needed) - np.exp(2)) >= 5e-4:
    needed += 1
for n in range(0, needed + 1, 2):
    print(f'up to x^{n}: {partial(2, n):.5f}')
print(f'highest power needed: {needed}')
```

```text
up to x^0: 1.00000
up to x^2: 5.00000
up to x^4: 7.00000
up to x^6: 7.35556
up to x^8: 7.38730
highest power needed: 9
```

## Check

```python
check(needed == 9, 'nine')
check(abs(partial(2, 30) - np.exp(2)) < 1e-12, 'converges')
print('ten terms')
```

```text
ten terms
```

### Answer

Ten terms, up to $x^9$.

## Limits

For large negative $x$ the terms are huge and cancel: the sum is useless in floating point. Compute $1/e^{|x|}$ instead.

## Exercises

1. The series of $e^{-x}$?
2. Differentiate (1) term by term.

### Solutions

1. Alternating signs.
2. Each term becomes the previous one.

## Summary

- $e^x = \sum x^k/k!$: only sums and products, so it applies to anything that can be multiplied.
