# 1.7 Three dimensions, then n

**Question.** In a cube of 100 dimensions, what is the angle between the main diagonal and an edge?

**You need:** 1.4, 1.5. **You get:** the same rules for lists of any length, and a first surprise of many dimensions.

## The picture

In three dimensions we can still see it:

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
plt.figure(figsize=(7, 6))
ax = space(1.2, 20, -65)
for x, y in [(0, 0), (1, 0), (0, 1), (1, 1)]:
    ax.plot([x, x], [y, y], [0, 1], color=GRAY, linewidth=1)
    ax.plot([0, 1], [x, x], [y, y], color=GRAY, linewidth=1)
    ax.plot([x, x], [0, 1], [y, y], color=GRAY, linewidth=1)
arrow3(ax, [1, 1, 1], BLACK, 'diagonal')
arrow3(ax, [1, 0, 0], BLUE, 'edge')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A vector of $\mathbb{R}^n$ is a list of $n$ numbers. Sum, scaling and dot product work component by component:

$$a \cdot b = \sum_{i=1}^{n} a_i b_i, \qquad \lVert a\rVert = \sqrt{a\cdot a} \tag{1}$$

The diagonal is $(1, 1, \dots, 1)$ and an edge $(1, 0, \dots, 0)$, so

$$\cos\theta = \frac{1}{\sqrt{n}} \tag{2}$$

## Compute

```python
def angle_in_cube(dim):
    diagonal = np.ones(dim)
    edge = np.zeros(dim)
    edge[0] = 1
    return np.degrees(np.arccos(np.dot(diagonal, edge) / (np.linalg.norm(diagonal) * np.linalg.norm(edge))))

for dim in [2, 3, 10, 100, 10000]:
    print(f'n = {dim:6}: {num(angle_in_cube(dim), 2)} degrees, diagonal length {num(np.sqrt(dim), 2)}')
```

```text
n =      2: 45 degrees, diagonal length 1.41
n =      3: 54.74 degrees, diagonal length 1.73
n =     10: 71.57 degrees, diagonal length 3.16
n =    100: 84.26 degrees, diagonal length 10
n =  10000: 89.43 degrees, diagonal length 100
```

```python
dims = np.arange(1, 201)
plt.figure()
plt.plot(dims, [angle_in_cube(k) for k in range(1, 201)], color=BLUE, linewidth=2)
plt.grid(True); plt.xlabel('dimension n'); plt.ylabel('angle (degrees)'); plt.title('the diagonal turns away from every edge')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

Random directions in many dimensions are nearly at right angles to each other:

```python
rng = np.random.default_rng(2)
for dim in [2, 10, 1000]:
    total = 0.0
    for i in range(200):
        a, b = rng.standard_normal(dim), rng.standard_normal(dim)
        total += abs(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
    print(f'n = {dim:5}: mean |cos| = {num(total / 200, 3)}')
```

```text
n =     2: mean |cos| = 0.602
n =    10: mean |cos| = 0.263
n =  1000: mean |cos| = 0.026
```

## Check

```python
check(abs(angle_in_cube(100) - np.degrees(np.arccos(0.1))) < 1e-9, 'formula (2)')
print(num(np.degrees(np.arccos(0.1)), 2))
```

```text
84.26
```

### Answer

About $84.26°$: in 100 dimensions the diagonal is almost at right angles to each edge.

## Limits

We cannot draw 100 dimensions. Pictures of 2 and 3 dimensions guide us, and the dot product tells when they mislead.

## Exercises

1. What is the length of the diagonal of a unit cube in 4 dimensions?
2. Are $(1,1,1,1)$ and $(1,-1,1,-1)$ at right angles?

### Solutions

1. $\sqrt4 = 2$.
2. Yes: $1 - 1 + 1 - 1 = 0$.

## Summary

- The rules of the plane hold for lists of any length.
- Length and angle are defined by the dot product.
- In many dimensions, nearly everything is nearly at right angles.
