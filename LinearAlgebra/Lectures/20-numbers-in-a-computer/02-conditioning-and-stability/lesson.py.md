# 20.2 Conditioning and stability

**Question.** An answer is wrong: is the problem to blame, or the method?

**You need:** 17.8, 20.1. **You get:** the two different culprits.

## The picture

Computing $1 - \cos x$ for small $x$: the problem is harmless, one formula is not.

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
x = np.logspace(-9, -1, 100)

def bad(v):
    return 1 - np.cos(v)

def good(v):
    return 2 * np.sin(v / 2) ** 2

plt.figure(figsize=(8, 4.5))
plt.loglog(x, np.abs(bad(x) - good(x)) / good(x) + 1e-17, color=ORANGE, linewidth=2, label='relative error of 1 - cos x')
plt.xlabel('x'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Conditioning** belongs to the problem: how much the exact answer moves when the data move ($\kappa$). **Stability** belongs to the algorithm: a stable one gives the exact answer to nearby data. Then

$$\text{error} \lesssim \kappa \times u \tag{1}$$

## Compute

```python
t = 1e-8
print(f'1 - cos(1e-8)      = {bad(t):.6G}')
print(f'2 sin^2(1e-8 / 2)  = {good(t):.6G}')
```

```text
1 - cos(1e-8)      = 0
2 sin^2(1e-8 / 2)  = 5E-17
```

## Check

```python
check(bad(t) == 0 and abs(good(t) / 5e-17 - 1) < 1e-9, 'all digits lost against none')
print('same mathematics, different arithmetic')
```

```text
same mathematics, different arithmetic
```

### Answer

Look at $\kappa$: if it is small and the result is bad, the method is unstable. Here subtracting two nearly equal numbers throws the digits away.

## Limits

No algorithm can rescue an ill-conditioned problem from uncertain data.

## Exercises

1. Which is ill-conditioned: a rotation or nearly parallel equations?
2. A stable way for $\sqrt{x+1} - \sqrt x$, large $x$?

### Solutions

1. The equations.
2. $1/(\sqrt{x+1} + \sqrt x)$.

## Summary

- Conditioning: the question. Stability: the method.
