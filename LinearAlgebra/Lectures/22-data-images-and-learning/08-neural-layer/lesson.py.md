# 22.8 A neural network layer: a linear map and a bend

**Question.** Can a matrix separate the points of "exclusive or"?

**You need:** 3.1, 12.8. **You get:** why layers need a non-linearity.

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
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
```

```python
inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
target = np.array([0, 1, 1, 0])
W = np.array([[1, 1], [1, 1]])
bias = np.array([0, -1])
hidden = np.maximum(0, inputs @ W.T + bias)
plt.figure(figsize=(10, 4.5))
plt.subplot(1, 2, 1)
for i in range(4):
    plt.plot([inputs[i, 0]], [inputs[i, 1]], 'o', color=ORANGE if target[i] == 1 else BLUE, markersize=14)
plt.xlim(-0.5, 1.5); plt.ylim(-0.5, 1.5); plt.title('inputs: not separable by a line')
plt.subplot(1, 2, 2)
for i in range(4):
    plt.plot([hidden[i, 0]], [hidden[i, 1]], 'o', color=ORANGE if target[i] == 1 else BLUE, markersize=14)
plt.plot([0, 2.5], [-0.25, 1], '--', color=GRAY)
plt.xlim(-0.5, 2.5); plt.ylim(-0.5, 1.5); plt.title('after the layer: separable')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$h = \sigma(Wx + b), \qquad y = c^\mathsf{T}h \tag{1}$$

Without $\sigma$, two layers are one matrix: $W_2(W_1x) = (W_2W_1)x$. The bend folds the plane so that a later line can separate.

## Compute

```python
c = np.array([1, -2])
output = hidden @ c
print(f'outputs {show(output, 0)}')
A = np.array([[0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 1]])
best = np.linalg.solve(A.T @ A, A.T @ target)
print(f'best purely linear fit: {show(A @ best, 2)}')
```

```text
outputs [0 1 1 0]
best purely linear fit: [0.5 0.5 0.5 0.5]
```

## Check

```python
check(np.array_equal(output, target), 'exclusive or computed')
check(np.abs(A @ best - 0.5).max() < 1e-9, 'a linear map can only say one half')
print('one bend is enough here')
```

```text
one bend is enough here
```

### Answer

No: the best linear map answers 0.5 everywhere. With one layer and a bend, yes.

## Limits

Here the weights were chosen by hand; training finds them by gradient descent (22.7), with no guarantee of the best.

## Exercises

1. Two linear layers without $\sigma$: what are they?
2. Shape of $W$ from 784 inputs to 10 outputs?

### Solutions

1. One linear layer.
2. $10\times784$.

## Summary

- Networks are matrices with bends between them.
