# 1.3 Linear combinations: what two arrows can reach

**Question.** A crane can move only along $a = (2, 1)$ and along $b = (1, 3)$, as far as it likes, forwards or backwards. Can it reach $(5, 10)$?

**You need:** 1.2. **You get:** linear combinations, and what set of places they fill.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
a, b = np.array([2, 1]), np.array([1, 3])

plt.figure()
points = np.array([i * a + k * b for i in range(-4, 5) for k in range(-4, 5)])
plt.plot(points[:, 0], points[:, 1], 'o', color=GRAY, markersize=4)
arrow(a, BLUE, 'a'); arrow(b, ORANGE, 'b')
plt.plot([5], [10], 'o', color=BLACK, markersize=9, label='target')
plt.axis('equal'); plt.xlim(-6, 10); plt.ylim(-4, 12); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The grey points are the combinations with whole weights. With all real weights they fill the whole plane.

## Equations

A **linear combination** of $a$ and $b$ is

$$x\,a + y\,b \tag{1}$$

with any numbers $x, y$. Reaching the target means

$$\begin{aligned} 2x + y &= 5 \\ x + 3y &= 10 \end{aligned} \tag{2}$$

## Compute

```python
w = np.linalg.solve(np.column_stack([a, b]), [5, 10])
print('weights: ' + show(w, 4))
```

```text
weights: [1 3]
```

Now two arrows on one line, $a$ and $c = (4, 2) = 2a$:

```python
c = np.array([4, 2])
points = np.array([x * a + y * c for x in np.arange(-2, 2.1, 0.5) for y in np.arange(-1, 1.1, 0.25)])
plt.figure()
plt.plot(points[:, 0], points[:, 1], 'o', color=GRAY, markersize=4)
arrow(c, ORANGE, 'c = 2a'); arrow(a, BLUE, 'a')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left'); plt.title('dependent arrows fill only a line')
plt.show()
print('rank of [a b] =', np.linalg.matrix_rank(np.column_stack([a, b])))
print('rank of [a c] =', np.linalg.matrix_rank(np.column_stack([a, c])))
```

![Figure 2](lesson.py_images/cell-007-1.png)

```text
rank of [a b] = 2
rank of [a c] = 1
```

## Check

```python
reached = w[0] * a + w[1] * b
print(show(reached, 4))
check(abs(reached[0] - 5) < 1e-12 and abs(reached[1] - 10) < 1e-12, 'target reached')
```

```text
[5 10]
```

### Answer

Yes: once along $a$ and three times along $b$.

## Limits

Two arrows fill the plane only when neither is a multiple of the other. In space, two arrows never fill everything: their combinations are at most a plane (6.3).

## Exercises

1. Reach $(3, 4)$ with $a$ and $b$.
2. Do $(1, 0)$, $(0, 1)$, $(1, 1)$ give more than the first two?

### Solutions

1. $x = 1$, $y = 1$.
2. No: the third is the sum of the first two.

## Summary

- $x a + y b$ is a linear combination.
- Two arrows on different lines reach every point of the plane, in one way.
- Two arrows on one line reach only that line.
