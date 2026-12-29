# 20.3 Why pivoting matters

**Question.** Solve $10^{-20}x + y = 1$, $x + y = 2$ by elimination. What can go wrong?

**You need:** 5.4, 20.1. **You get:** the reason for row exchanges.

## The picture

The two lines cross at a good angle: the problem is well conditioned.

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
plt.figure(figsize=(6, 5))
x = np.linspace(0, 2, 2)
plt.plot(x, 1 - 1e-20 * x, color=BLUE, linewidth=2, label='1e-20 x + y = 1')
plt.plot(x, 2 - x, color=ORANGE, linewidth=2, label='x + y = 2')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Without exchange the multiplier is $10^{20}$, and row 2 becomes $(1 - 10^{20})y = 2 - 10^{20}$. In floating point the 1 and the 2 vanish. **Partial pivoting** takes the largest entry of the column as pivot, so every multiplier is at most 1.

## Compute

```python
eps = 1e-20
m = 1 / eps
y = (2 - m * 1) / (1 - m * 1)
x_bad = (1 - y) / eps
print(f'without exchange: x = {x_bad:.15g}, y = {y:.15g}')
good = np.linalg.solve(np.array([[eps, 1], [1, 1]]), np.array([1, 2]))
print(f'with exchange:    x = {good[0]:.15g}, y = {good[1]:.15g}')
```

```text
without exchange: x = 0, y = 1
with exchange:    x = 1, y = 1
```

## Check

```python
check(x_bad == 0 and y == 1, 'x completely wrong')
check(abs(good[0] - 1) < 1e-12 and abs(good[1] - 1) < 1e-12, 'x = 1, y = 1')
print('the library pivots')
```

```text
the library pivots
```

### Answer

A tiny pivot wipes out the other equation: $x$ comes out 0 instead of 1.

## Limits

Partial pivoting is very good in practice, but there are contrived matrices where it still grows errors.

## Exercises

1. Largest multiplier with partial pivoting?
2. Do positive definite matrices need exchanges?

### Solutions

1. 1.
2. No.

## Summary

- Small pivots are dangerous; exchange rows.
