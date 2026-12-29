# 22.7 Gradient descent on a quadratic

**Question.** Why does downhill walking crawl along a narrow valley?

**You need:** 16.4, 14.4. **You get:** the role of the condition number in training.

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
```

```python
A = np.array([[1, 0], [0, 25]])

def walk(step, count):
    path = [np.array([4.0, 1.0])]
    for k in range(count):
        path.append(path[-1] - step * (A @ path[-1]))
    return np.array(path)

g = np.linspace(-4.5, 4.5, 60)
h = np.linspace(-1.5, 1.5, 60)
u, v = np.meshgrid(g, h)
plt.figure(figsize=(9, 4.5))
plt.contour(g, h, 0.5 * (u * u + 25 * v * v), [0.5, 2, 4.5, 8, 12.5], colors=GRAY)
zig = walk(0.075, 30)
plt.plot(zig[:, 0], zig[:, 1], 'o-', color=ORANGE, label='step 0.075')
slow = walk(0.02, 30)
plt.plot(slow[:, 0], slow[:, 1], 'o-', color=BLUE, label='step 0.02')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For $f = \tfrac12x^\mathsf{T}Ax$: $x_{k+1} = (I - \eta A)x_k$. It converges when $\eta < 2/\lambda_{\max}$; the best step is $2/(\lambda_{\max} + \lambda_{\min})$, with rate

$$\frac{\kappa - 1}{\kappa + 1} \tag{1}$$

## Compute

```python
def rate(step):
    return max(abs(1 - step * 1), abs(1 - step * 25))

for step in (0.02, 2.0 / 26, 0.079, 0.081):
    print(f'step {num(step)}: factor {num(rate(step), 3)}')
```

```text
step 0.02: factor 0.98
step 0.0769: factor 0.923
step 0.079: factor 0.975
step 0.081: factor 1.025
```

## Check

```python
check(abs(rate(2.0 / 26) - 24.0 / 26) < 1e-12, '(k-1)/(k+1)')
check(rate(0.081) > 1 and np.linalg.norm(walk(0.081, 50)[-1]) > 1, 'diverges just above 2/25')
print('steep directions limit the step, flat ones set the time')
```

```text
steep directions limit the step, flat ones set the time
```

### Answer

The step is limited by the steepest direction, so the flat one advances very little each time.

## Limits

Real losses are not quadratic; momentum and rescaling help, as conjugate gradients do exactly here.

## Exercises

1. Steps needed when $A = I$ with $\eta = 1$?
2. Effect of rescaling $y$ by 5?

### Solutions

1. One.
2. $\kappa$ becomes 1.

## Summary

- Training speed is a matter of eigenvalue spread.
