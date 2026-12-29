# 8.4 Oblique grids in the plane

**Question.** With $b_1 = (1,0)$ and $b_2 = (1,1)$, what are the coordinates of $(3, 2)$? Are they the shadows on the two arrows?

**You need:** 1.5, 8.1. **You get:** how to read coordinates on a slanted grid.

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
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
B = np.array([[1, 1], [0, 1]])
v = np.array([3, 2])
c = np.linalg.solve(B, v)

plt.figure()
transformed_grid(B, extent=4, color='#d0d0d0')
arrow(B[:, 0], BLUE, label='b1'); arrow(B[:, 1], ORANGE, label='b2')
arrow(v, BLACK, label='v')
plt.plot([v[0], c[0]], [v[1], 0], '--', color=ORANGE, linewidth=1.5)
plt.plot([v[0], c[1]], [v[1], c[1]], '--', color=BLUE, linewidth=1.5)
plt.axis('equal'); plt.xlim(-1, 5); plt.ylim(-1, 4); plt.legend(loc='upper left')
plt.show()
print('coordinates: ' + show(c, 2))
```

![Figure 1](lesson.py_images/cell-003-1.png)

```text
coordinates: [1 2]
```

To read a coordinate, go from the tip **parallel to the other arrow**, not at right angles.

## Equations

The rows $r_1, r_2$ of $B^{-1}$ read one coordinate each:

$$c_i = r_i \cdot v, \qquad r_i \cdot b_j = \begin{cases}1 & i = j\\0 & i\neq j\end{cases} \tag{1}$$

So $r_1$ is at right angles to $b_2$, and $r_2$ to $b_1$. They form the **dual basis**.

## Compute

```python
Bi = np.linalg.inv(B)
r1, r2 = Bi[0], Bi[1]
print(f'r1 = {show(r1, 2)}, r2 = {show(r2, 2)}')
print(f'r1.v = {num(r1 @ v)}, r2.v = {num(r2 @ v)}')
shadow1 = (v @ B[:, 0]) / (B[:, 0] @ B[:, 0])
shadow2 = (v @ B[:, 1]) / (B[:, 1] @ B[:, 1])
print(f'shadows: {num(shadow1, 2)}, {num(shadow2, 2)}')
```

```text
r1 = [1 -1], r2 = [0 1]
r1.v = 1, r2.v = 2
shadows: 3, 2.5
```

## Check

```python
rebuilt = c[0] * B[:, 0] + c[1] * B[:, 1]
from_shadows = shadow1 * B[:, 0] + shadow2 * B[:, 1]
print(f'with coordinates {show(rebuilt, 2)}, with shadows {show(from_shadows, 2)}')
check(np.array_equal(rebuilt, v), 'coordinates rebuild v')
check(np.linalg.norm(from_shadows - v) > 1, 'shadows do not')
```

```text
with coordinates [3 2], with shadows [5.5 2.5]
```

### Answer

The coordinates are $(1, 2)$. The shadows are 3 and 2.5: not the same, and they do not rebuild the arrow.

## Limits

Shadows and coordinates coincide when the basis arrows have length 1 and are at right angles (10.1). That is why such bases are loved.

## Exercises

1. Which vectors have first coordinate 0 in this basis?
2. What is the dual of the standard basis?

### Solutions

1. The multiples of $b_2$.
2. Itself.

## Summary

- Coordinates are read parallel to the other axis.
- The rows of $B^{-1}$ compute them.
- Only for orthonormal bases are they dot products with the basis itself.
