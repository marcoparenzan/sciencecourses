# 8.9 Active and passive: moving the arrow or moving the axes

**Question.** "Rotate by $30°$." The arrow $(2, 0)$ becomes $(1.732, 1)$ in one program and $(1.732, -1)$ in another. Who is wrong?

**You need:** 2.4, 8.1. **You get:** the two meanings of one rotation matrix.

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
angle = np.pi / 6
R = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
v = np.array([2, 0])
active = R @ v
passive = np.linalg.solve(R, v)

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(np.eye(2), extent=2, color='#d0d0d0'); arrow(v, GRAY); arrow(active, BLACK); plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.title('the arrow turns')
plt.subplot(1, 2, 2); transformed_grid(R, extent=2, color='#d0d0d0'); arrow(R[:, 0], BLUE); arrow(R[:, 1], ORANGE); arrow(v, BLACK); plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.title('the axes turn')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Active:** the arrow moves, the axes stay.

$$v' = R v \tag{1}$$

**Passive:** the arrow stays, the axes turn by $R$; the new coordinates are

$$[v]_R = R^{-1}v = R^\mathsf{T} v \tag{2}$$

Turning the axes one way looks, from the axes, like turning the arrow the other way.

## Compute

```python
print('active:  ' + show(active, 3))
print('passive: ' + show(passive, 3))
```

```text
active:  [1.732 1]
passive: [1.732 -1]
```

## Check

In the passive case the arrow itself is unchanged:

```python
print('R times the new numbers: ' + show(R @ passive, 3))
check(np.linalg.norm(R @ passive - v) < 1e-12, 'same arrow')
check(abs(active[1] - 1) < 1e-12 and abs(passive[1] + 1) < 1e-12, 'opposite angles')
```

```text
R times the new numbers: [2 0]
```

### Answer

Neither: one turns the arrow, the other the axes. Always say which.

## Limits

The same ambiguity exists for every change of basis; it returns in quantum mechanics as the two "pictures" of time evolution (24.3).

## Exercises

1. The axes turn by $90°$. What are the new coordinates of $(1, 0)$?
2. When do active and passive agree?

### Solutions

1. $(0, -1)$.
2. When $R = R^{-1}$, for example a mirror or a half turn.

## Summary

- Active: $Rv$. Passive: $R^{-1}v$.
- One matrix, two stories.
