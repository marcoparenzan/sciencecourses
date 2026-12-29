# 2.8 Movements of 3D space

**Question.** A box corner is at $(1, 0, 1)$. We turn the box by $90°$ about the vertical axis. Where is the corner, and would two turns about different axes give the same result in either order?

**You need:** 2.4, 2.7. **You get:** 3×3 matrices read by columns, and rotations in space.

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
def rz(d):
    t = np.radians(d)
    return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])

def rx(d):
    t = np.radians(d)
    return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])

def frame(M, cell):
    ax = space(1.1, 22, -55, cell=cell)
    for j, color in enumerate([BLUE, ORANGE, GREEN]):
        arrow3(ax, M[:, j], color)
    arrow3(ax, M @ [1, 0, 1], BLACK)
    return ax

plt.figure(figsize=(12, 4.5))
frame(np.eye(3), (1, 3, 1)).set_title('start')
frame(rz(90), (1, 3, 2)).set_title('turn about z')
frame(rx(90) @ rz(90), (1, 3, 3)).set_title('then about x')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Blue, orange, green: the images of $e_1, e_2, e_3$. Black: the corner.

## Equations

A turn about the $z$ axis leaves $e_3$ alone and turns the other two as in the plane:

$$R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad R_x(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix} \tag{1}$$

## Compute

```python
corner = np.array([1, 0, 1])
print('after Rz(90):        ' + show(rz(90) @ corner, 2))
z_then_x = rx(90) @ (rz(90) @ corner)
x_then_z = rz(90) @ (rx(90) @ corner)
print('z first, then x:     ' + show(z_then_x, 2))
print('x first, then z:     ' + show(x_then_z, 2))
```

```text
after Rz(90):        [0 1 1]
z first, then x:     [0 -1 1]
x first, then z:     [1 1 0]
```

## Check

A rotation keeps lengths and has determinant $+1$:

```python
M = rx(90) @ rz(90)
print(f'length {num(np.linalg.norm(z_then_x))} (was {num(np.linalg.norm(corner))}), det {num(np.linalg.det(M))}')
check(np.linalg.norm(rz(90) @ corner - [0, 1, 1]) < 1e-12, '(0, 1, 1)')
check(np.linalg.norm(z_then_x - x_then_z) > 0.5, 'the order matters')
```

```text
length 1.4142 (was 1.4142), det 1
```

### Answer

After the turn about $z$ the corner is at $(0, 1, 1)$. No: turning about $z$ then $x$ and about $x$ then $z$ end in different places.

## Limits

These are turns about the coordinate axes. A turn about any axis is built in 15.10.

## Exercises

1. Write the mirror on the plane $z = 0$.
2. What is its determinant?

### Solutions

1. $\operatorname{diag}(1, 1, -1)$.
2. $-1$: orientation is reversed.

## Summary

- The three columns are the images of $e_1, e_2, e_3$.
- A rotation has one direction that stays: its axis.
- Rotations in space do not commute.
