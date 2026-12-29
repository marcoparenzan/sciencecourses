# 2.4 Rotations

**Question.** A clock hand reaches from the centre to $(2, 0)$. Where is its tip after a turn of $60°$ counterclockwise?

**You need:** 2.1, sine and cosine. **You get:** the rotation matrix, derived by reading its columns.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
def rotation(deg):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(np.eye(2)); arrow([1, 0], BLUE); arrow([0, 1], ORANGE); plt.axis('equal'); plt.xlim(-4.5, 4.5); plt.ylim(-4.5, 4.5); plt.title('before')
plt.subplot(1, 2, 2); transformed_grid(rotation(30)); arrow(rotation(30)[:, 0], BLUE); arrow(rotation(30)[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-4.5, 4.5); plt.ylim(-4.5, 4.5); plt.title('turned by 30 degrees')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The grid turns as a rigid body: squares stay squares of the same size.

## Equations

Turn the basis arrows by $\theta$: $e_1$ lands on $(\cos\theta, \sin\theta)$ and $e_2$ on $(-\sin\theta, \cos\theta)$. These are the columns:

$$R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \tag{1}$$

Turning by $\alpha$ and then by $\beta$ is turning by $\alpha + \beta$. Turning back is $R(-\theta)$, the transpose of $R(\theta)$.

## Compute

```python
tip = rotation(60) @ [2, 0]
print('tip: ' + show(tip, 4))

plt.figure()
t = np.linspace(0, 2 * np.pi, 200)
plt.plot(2 * np.cos(t), 2 * np.sin(t), color=GRAY, linewidth=0.8)
for deg in range(0, 360, 30):
    arrow(rotation(deg) @ [2, 0], '#cccccc', width=1)
arrow([2, 0], BLUE, 'start')
arrow(tip, ORANGE, 'after 60 degrees')
plt.axis('equal'); plt.legend(loc='lower left')
plt.show()
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
tip: [1 1.7321]
```

## Check

Length is kept, the angle is the one asked, and $R^\mathsf{T} R = I$:

```python
R = rotation(60)
print(f'length {num(np.linalg.norm(tip))}, angle {num(np.degrees(np.arctan2(tip[1], tip[0])))}')
print(showm(R.T @ R))
check(abs(tip[0] - 1) < 1e-12 and abs(tip[1] - np.sqrt(3)) < 1e-12, '(1, sqrt 3)')
```

```text
length 2, angle 60
[ 1  0 ]
[ 0  1 ]
```

### Answer

At $(1, \sqrt3) \approx (1, 1.732)$.

## Limits

A rotation of the plane turns about the origin. In space the axis matters and the order of two turns does too (2.8).

## Exercises

1. Turn $(4, 3)$ by $90°$.
2. What is $R(180°)$?

### Solutions

1. $(-3, 4)$.
2. $-I$: every arrow is reversed.

## Summary

- The columns of $R(\theta)$ are the turned basis arrows.
- Rotations keep lengths, angles and orientation.
- $R(\theta)^{-1} = R(\theta)^\mathsf{T} = R(-\theta)$.
