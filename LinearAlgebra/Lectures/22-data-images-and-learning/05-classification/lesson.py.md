# 22.5 Classification by projection

**Question.** Two clouds of points: along which direction are they best told apart?

**You need:** 22.2, 9.3. **You get:** Fisher's linear discriminant.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
rng = np.random.default_rng(19)

def point(mx, my):
    a, b = 2 * rng.standard_normal(), 0.5 * rng.standard_normal()
    return [mx + 0.8 * a - 0.6 * b, my + 0.6 * a + 0.8 * b]

first = np.array([point(0, 0) for i in range(200)])
second = np.array([point(2.2, 0) for i in range(200)])

def scatter_matrix(c):
    X = c - c.mean(axis=0)
    return X.T @ X

gap = second.mean(axis=0) - first.mean(axis=0)
w = np.linalg.solve(scatter_matrix(first) + scatter_matrix(second), gap)
w = w / np.linalg.norm(w)
plt.figure(figsize=(6, 6))
plt.plot(first[:, 0], first[:, 1], 'o', color=BLUE, markersize=3)
plt.plot(second[:, 0], second[:, 1], 'o', color=ORANGE, markersize=3)
arrow(3 * w, BLACK, label='discriminant direction')
plt.axis('equal'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Maximise the separation of the projected means against the spread:

$$w \propto S_W^{-1}(\mu_2 - \mu_1) \tag{1}$$

Then classify by comparing $w^\mathsf{T}x$ with a threshold: a hyperplane.

## Compute

```python
def accuracy(direction):
    threshold = (direction @ first.mean(axis=0) + direction @ second.mean(axis=0)) / 2
    return (np.sum(first @ direction < threshold) + np.sum(second @ direction >= threshold)) / 400.0

straight = gap / np.linalg.norm(gap)
print(f'accuracy along the means: {num(accuracy(straight), 3)}, along Fisher: {num(accuracy(w), 3)}')
```

```text
accuracy along the means: 0.75, along Fisher: 0.927
```

## Check

```python
check(accuracy(w) > 0.85 and accuracy(w) > accuracy(straight) + 0.1, 'clearly better than the line of the means')
print('the shape of the clouds matters')
```

```text
the shape of the clouds matters
```

### Answer

Not along the line joining the means, but along that line corrected by the inverse scatter matrix.

## Limits

It assumes clouds of similar shape separable by a flat boundary.

## Exercises

1. When is $w$ parallel to $\mu_2 - \mu_1$?
2. The boundary in 3D?

### Solutions

1. When $S_W$ is a multiple of $I$.
2. A plane.

## Summary

- A classifier can be one dot product.
