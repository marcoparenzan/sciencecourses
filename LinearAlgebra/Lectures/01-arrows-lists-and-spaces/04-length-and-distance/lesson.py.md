# 1.4 Length and distance

**Question.** How far is it from $(1, 2)$ to $(7, 10)$, in a straight line and along streets that run east and north?

**You need:** Pythagoras' theorem, 1.2. **You get:** the norm of a vector, and that there is more than one.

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
p, q = np.array([1, 2]), np.array([7, 10])
d = q - p

plt.figure()
arrow(d, BLACK, 'q - p', start=p)
plt.plot([p[0], q[0], q[0]], [p[1], p[1], q[1]], color=ORANGE, linewidth=2, label='along the streets')
plt.plot([p[0], q[0]], [p[1], q[1]], 'o', color=GRAY)
plt.grid(True); plt.axis('equal'); plt.xlim(0, 9); plt.ylim(1, 11); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The length, or **norm**, of $v$ is the hypotenuse of its components:

$$\lVert v \rVert = \sqrt{v_1^2 + v_2^2} \tag{1}$$

The distance of two points is $\lVert q - p \rVert$. Scaling scales the length, $\lVert t v \rVert = \lvert t \rvert\,\lVert v \rVert$, and $v / \lVert v \rVert$ has length 1: a **unit vector**, pure direction.

Along the streets we add the absolute values instead:

$$\lVert v \rVert_1 = \lvert v_1\rvert + \lvert v_2 \rvert \tag{2}$$

## Compute

```python
straight = np.linalg.norm(d)
streets = np.sum(np.abs(d))
unit = d / straight
print(f'straight {num(straight, 2)}, streets {num(streets, 2)}')
print('unit vector ' + show(unit, 2))
```

```text
straight 10, streets 14
unit vector [0.6 0.8]
```

The points at distance 1 from the origin depend on the norm:

```python
t = np.linspace(0, 2 * np.pi, 400)
plt.figure()
plt.plot(np.cos(t), np.sin(t), color=BLUE, linewidth=2, label='straight')
plt.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color=ORANGE, linewidth=2, label='streets')
plt.plot([1, -1, -1, 1, 1], [1, 1, -1, -1, 1], color=GREEN, linewidth=2, label='largest component')
plt.grid(True); plt.axis('equal'); plt.xlim(-1.5, 2.8); plt.ylim(-1.5, 1.5); plt.legend(loc='upper right'); plt.title('three unit circles')
plt.show()
```

![Figure 2](lesson.py_images/cell-007-1.png)

## Check

```python
check(abs(np.linalg.norm(unit) - 1) < 1e-12, 'unit length')
check(straight <= streets, 'the straight line is the shortest')
print(show(unit * straight, 2))
```

```text
[6 8]
```

### Answer

10 in a straight line, 14 along the streets.

## Limits

Lengths need the same unit on both axes. A "distance" between a list of an age in years and an income in euro has no meaning until the units are chosen (22.2).

## Exercises

1. What is the length of $(2, -3, 6)$?
2. Give the unit vector along $(0, -5)$.

### Solutions

1. $\sqrt{4 + 9 + 36} = 7$.
2. $(0, -1)$.

## Summary

- The norm is the length of the arrow; distance is the norm of the difference.
- Dividing by the norm leaves the direction.
- Other norms measure length in other ways and draw other unit circles.
