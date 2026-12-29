# 1.2 Adding arrows and scaling them

**Question.** A boat moves $(3, 1)$ km per hour through the water, and the water moves $(1, 2)$. Where is the boat after one hour, and after half an hour?

**You need:** 1.1. **You get:** the two operations on which all of linear algebra is built.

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
a, b = np.array([3, 1]), np.array([1, 2])
total = a + b

plt.figure()
arrow(a, BLUE, 'a: the boat')
arrow(b, ORANGE, 'then b: the water', start=a)
arrow(b, ORANGE, width=1)
arrow(a, BLUE, start=b, width=1)
arrow(total, BLACK, 'a + b')
plt.grid(True); plt.axis('equal'); plt.xlim(-1, 6); plt.ylim(-1, 4); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Head to tail, in either order, we arrive at the same place: the two paths are the sides of a parallelogram.

## Equations

$$a + b = \begin{bmatrix} a_1 + b_1 \\ a_2 + b_2 \end{bmatrix}, \qquad t\,a = \begin{bmatrix} t a_1 \\ t a_2 \end{bmatrix} \tag{1}$$

The number $t$ is a **scalar**: it stretches ($t > 1$), shrinks ($0 < t < 1$) or reverses ($t < 0$) the arrow. Subtraction is $a - b = a + (-1)\,b$.

## Compute

```python
half = 0.5 * total
print('after 1 h:   ' + show(total, 2))
print('after 1/2 h: ' + show(half, 2))

plt.figure()
for t in [2.0, 1.0, 0.5, -1.0]:
    arrow(t * total, ORANGE if t < 0 else BLUE, width=3 if t == 1 else 1)
plt.plot([2 * total[0], -total[0]], [2 * total[1], -total[1]], '--', color=GRAY, linewidth=1)
plt.grid(True); plt.axis('equal'); plt.title('multiples of a + b lie on one line')
plt.show()
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
after 1 h:   [4 3]
after 1/2 h: [2 1.5]
```

## Check

Order does not matter, and scaling a sum is summing the scaled arrows:

```python
check(np.array_equal(a + b, b + a), 'a + b = b + a')
left = 0.5 * total
right = 0.5 * a + 0.5 * b
print(show(left, 2) + ' = ' + show(right, 2))
check(np.array_equal(left, right), 't (a + b) = t a + t b')
```

```text
[2 1.5] = [2 1.5]
```

### Answer

After one hour at $(4, 3)$, after half an hour at $(2, 1.5)$.

## Limits

Velocities add like this at everyday speeds, not near the speed of light. Some things with a size and a direction do not add at all: rotations of a body in space depend on the order (2.8, 3.4).

## Exercises

1. Compute $2(1, -1) - 3(0, 2)$.
2. Which $b$ gives $(3, 1) + b = (0, 0)$?

### Solutions

1. $(2, -8)$.
2. $(-3, -1)$, the reversed arrow.

## Summary

- Sum: head to tail. Scaling: stretch along the same line.
- All multiples of one arrow fill a line through the origin.
