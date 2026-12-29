# 11.2 Sign and orientation

**Question.** What does a negative determinant mean?

**You need:** 11.1, 2.3. **You get:** orientation.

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
shape = np.array([[0, 1, 1, 0.4, 0.4, 0], [0, 0, 0.4, 0.4, 2, 2]])
plt.figure(figsize=(9, 4.5))
for k, M in ((1, np.array([[3, 1], [1, 2]])), (2, np.array([[1, 3], [2, 1]]))):
    plt.subplot(1, 2, k)
    image = M @ shape
    plt.fill(image[0], image[1], color=GRAY, alpha=0.5)
    arrow(M[:, 0], BLUE); arrow(M[:, 1], ORANGE)
    plt.axis('equal'); plt.grid(True); plt.xlim(-1, 7); plt.ylim(-1, 6); plt.title(f'det = {np.linalg.det(M):.0f}')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

In the first, going from blue to orange is counterclockwise, as for $e_1, e_2$. In the second it is clockwise: the letter is mirrored.

## Equations

$$\det[a\;b] = -\det[b\;a] \tag{1}$$

Positive: orientation kept. Negative: reversed. Zero: flattened.

## Compute

```python
print(f'det [a b] = {np.linalg.det([[3, 1], [1, 2]]):.0f}, det [b a] = {np.linalg.det([[1, 3], [2, 1]]):.0f}')
for name, M in (('rotation', [[0, -1], [1, 0]]), ('mirror', [[1, 0], [0, -1]]), ('projection', [[1, 0], [0, 0]])):
    print(f'{name}: {num(np.linalg.det(M), 0)}')
```

```text
det [a b] = 5, det [b a] = -5
rotation: 1
mirror: -1
projection: 0
```

## Check

```python
check(abs(np.linalg.det([[3, 1], [1, 2]]) - 5) < 1e-12 and abs(np.linalg.det([[1, 3], [2, 1]]) + 5) < 1e-12, 'sign flips with the order')
print('swapping the columns changes the sign')
```

```text
swapping the columns changes the sign
```

### Answer

The movement reverses orientation: it contains a mirror.

## Limits

In space the sign says whether a right-handed frame stays right-handed.

## Exercises

1. What is the determinant of the mirror $-I$ in space?
2. And of $-I$ in the plane?

### Solutions

1. $-1$.
2. $+1$: a half turn.

## Summary

- The sign of $\det$ is orientation.
