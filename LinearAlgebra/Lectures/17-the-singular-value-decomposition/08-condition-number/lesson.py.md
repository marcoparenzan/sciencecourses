# 17.8 Norms and the condition number

**Question.** How much can a small error in $b$ grow in the solution of a nearly singular system?

**You need:** 17.1. **You get:** $\sigma_{\max}/\sigma_{\min}$.

## The picture

Two almost parallel lines: a tiny shift moves the crossing far.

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
plt.figure(figsize=(7, 5))
x = np.linspace(-1, 3, 2)
plt.plot(x, 2 - x, color=BLUE, label='x + y = 2')
plt.plot(x, (2 - x) / 1.05, color=ORANGE, label='x + 1.05 y = 2')
plt.plot(x, (2.1 - x) / 1.05, '--', color=ORANGE, label='x + 1.05 y = 2.1')
plt.grid(True); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$\|A\| = \sigma_{\max}$ is the largest stretch. The **condition number** is

$$\kappa(A) = \sigma_{\max}/\sigma_{\min} \tag{1}$$

and relative errors obey $\dfrac{|\delta x|}{|x|} \le \kappa\,\dfrac{|\delta b|}{|b|}$.

## Compute

```python
A = np.array([[1, 1], [1, 1.05]])
S = np.linalg.svd(A)[1]
x1 = np.linalg.solve(A, np.array([2, 2]))
x2 = np.linalg.solve(A, np.array([2, 2.1]))
print(f'condition number {num(S[0] / S[1], 1)}')
print(f'x for b = (2, 2):   {show(x1, 3)}')
print(f'x for b = (2, 2.1): {show(x2, 3)}')
```

```text
condition number 82
x for b = (2, 2):   [2 0]
x for b = (2, 2.1): [0 2]
```

## Check

```python
grow = np.linalg.norm(x2 - x1) / np.linalg.norm(x1) / (0.1 / np.linalg.norm([2, 2]))
print(f'the error grew {num(grow, 1)} times')
check(grow <= S[0] / S[1] + 1e-9 and grow > 20, 'bounded by kappa, and large')
```

```text
the error grew 40 times
```

### Answer

Up to $\kappa \approx 82$ times here; a change of 5 % in one equation moves the solution from $(2,0)$ to $(0,2)$.

## Limits

The bound is the worst case; a particular error may hardly grow.

## Exercises

1. $\kappa$ of a rotation?
2. Does multiplying $A$ by 100 change $\kappa$?

### Solutions

1. 1.
2. No.

## Summary

- $\kappa$ measures how close the ellipse is to a segment.
