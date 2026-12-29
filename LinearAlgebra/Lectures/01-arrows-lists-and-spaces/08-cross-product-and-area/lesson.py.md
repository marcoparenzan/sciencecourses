# 1.8 The cross product and oriented area

**Question.** What is the area of the parallelogram with sides $a = (1, 2, 0)$ and $b = (0, 1, 2)$, and which way does it face?

**You need:** 1.5, 1.7. **You get:** a product of two vectors of space that is a third vector.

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
def space(radius=3, elevation=22, azimuth=-60, cell=(1, 1, 1)):
    """3-D axes: a box of half side radius, seen from this direction."""
    ax = plt.subplot(*cell, projection='3d')
    ax.set_xlim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_ylim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_zlim(-radius, radius)
    ax.view_init(elevation, azimuth)
    return ax
def arrow3(ax, v, color=BLUE, label=None, width=2):
    ax.quiver(0, 0, 0, v[0], v[1], v[2], color=color, label=label, linewidth=width)
```

```python
a, b = np.array([1, 2, 0]), np.array([0, 1, 2])
c = np.cross(a, b)

plt.figure(figsize=(7, 6))
ax = space(3, 22, -20)
arrow3(ax, a, BLUE, 'a'); arrow3(ax, b, ORANGE, 'b'); arrow3(ax, c, BLACK, 'a x b')
ab = a + b
ax.plot([a[0], ab[0], b[0]], [a[1], ab[1], b[1]], [a[2], ab[2], b[2]], color=GRAY, linewidth=1)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix} \tag{1}$$

It is at right angles to $a$ and to $b$, and its length is the area of the parallelogram:

$$\lVert a \times b \rVert = \lVert a\rVert\,\lVert b\rVert \sin\theta \tag{2}$$

Its direction follows the right hand: fingers from $a$ to $b$, thumb along $a\times b$. Therefore $b \times a = -(a\times b)$.

In the plane only the third component is left, a number with a sign: the **oriented area** $a_1 b_2 - a_2 b_1$.

## Compute

```python
print('a x b = ' + show(c, 0))
print(f'area = {num(np.linalg.norm(c))}')
print('b x a = ' + show(np.cross(b, a), 0))
```

```text
a x b = [4 -2 1]
area = 4.5826
b x a = [-4 2 -1]
```

## Check

Right angles, and the area again from lengths and angle:

```python
cos = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
area = np.linalg.norm(a) * np.linalg.norm(b) * np.sqrt(1 - cos * cos)
print(f'a.c = {np.dot(a, c)}, b.c = {np.dot(b, c)}, area from the angle = {num(area)}')
check(np.dot(a, c) == 0 and np.dot(b, c) == 0 and abs(area - np.linalg.norm(c)) < 1e-12, 'cross product')
```

```text
a.c = 0, b.c = 0, area from the angle = 4.5826
```

### Answer

The area is $\sqrt{21} \approx 4.583$; the parallelogram faces along $(4, -2, 1)$.

## Limits

A cross product with these properties exists in 3 dimensions (and, in another form, in 7). Area and volume in any dimension come from the determinant (11.1).

## Exercises

1. Compute $(1,0,0)\times(0,1,0)$.
2. What is $a \times a$?

### Solutions

1. $(0, 0, 1)$.
2. Zero: the parallelogram is flat.

## Summary

- $a \times b$ is at right angles to both, with length equal to the area.
- The order gives the orientation.
- In the plane, $a_1 b_2 - a_2 b_1$ is the signed area: it returns as the determinant.
