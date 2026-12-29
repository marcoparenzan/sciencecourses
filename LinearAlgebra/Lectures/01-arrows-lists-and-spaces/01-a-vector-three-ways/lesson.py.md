# 1.1 A vector three ways: arrow, list, point

**Question.** A drone flies 3 km east and 4 km north. Is this "a vector" a drawing, a pair of numbers or a place?

**You need:** the Cartesian plane. **You get:** the three readings of a vector, and when each is useful.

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
v = np.array([3, 4])

plt.figure()
arrow(v, BLUE, 'from the origin')
arrow([3, 4], ORANGE, 'from (2, -1)', start=(2, -1))
arrow([3, 4], GREEN, 'from (-4, 1)', start=(-4, 1))
plt.plot([3], [4], 'o', color=BLACK, label='the point (3, 4)')
plt.grid(True); plt.axis('equal'); plt.xlim(-5, 7); plt.ylim(-2, 6); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The three arrows have the same length and direction: they are **the same vector**.

| Reading | What it is | Good for |
|---|---|---|
| arrow | a length and a direction, anywhere | movements, forces, velocities |
| list | $(3, 4)$ | computing |
| point | the tip of the arrow that starts at the origin | pictures of sets: lines, planes |

## Equations

$$v = \begin{bmatrix} 3 \\ 4 \end{bmatrix} \tag{1}$$

The first number is the step to the right, the second the step up. From a start point $p$ the arrow ends at

$$q = p + v \tag{2}$$

so the vector between two points is their difference, $v = q - p$.

## Compute

```python
start, end = np.array([2, -1]), np.array([5, 3])
between = end - start
print('end - start =', show(between, 2))
```

```text
end - start = [3 4]
```

## Check

Every one of the three arrows must give the same difference:

```python
for p in [[0, 0], [2, -1], [-4, 1]]:
    p = np.array(p)
    q = p + v
    d = q - p
    print(f'from {show(p, 0)} to {show(q, 0)}: {show(d, 0)}')
    check(np.array_equal(d, v), 'same vector')
```

```text
from [0 0] to [3 4]: [3 4]
from [2 -1] to [5 3]: [3 4]
from [-4 1] to [-1 5]: [3 4]
```

### Answer

All three. The list $(3, 4)$ describes the arrow "3 east, 4 north"; drawn from the drone's base it also marks the place where the drone arrives.

## Limits

A point and a vector are not the same thing: adding two places (Rome plus Milan) has no meaning, while adding two movements does. The list looks the same, so we have to remember what it stands for. And the numbers depend on the chosen axes (8.1).

## Exercises

1. What vector leads from $(1, 1)$ to $(-2, 5)$?
2. Where does that vector end if it starts at $(4, 0)$?

### Solutions

1. $(-3, 4)$.
2. $(1, 4)$.

## Summary

- A vector is an arrow, a list and, from the origin, a point.
- Arrows with the same length and direction are equal.
- End minus start gives the vector.
