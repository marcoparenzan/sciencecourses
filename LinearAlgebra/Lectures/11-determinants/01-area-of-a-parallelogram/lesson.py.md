# 11.1 Area of a parallelogram

**Question.** By what factor does $\begin{bmatrix}3&1\\1&2\end{bmatrix}$ enlarge areas?

**You need:** 2.1, 1.8. **You get:** the determinant as an area.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
A = np.array([[3, 1], [1, 2]])
plt.figure()
plt.fill([0, 1, 1, 0], [0, 0, 1, 1], color=GRAY, alpha=0.6, label='unit square')
plt.fill([0, 3, 4, 1], [0, 1, 3, 2], color=BLUE, alpha=0.3, label='its image')
arrow(A[:, 0], BLUE); arrow(A[:, 1], ORANGE)
plt.grid(True); plt.axis('equal'); plt.xlim(-0.5, 5); plt.ylim(-0.5, 4); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The unit square becomes the parallelogram on the columns. Its signed area is the **determinant**:

$$\det\begin{bmatrix}a&b\\c&d\end{bmatrix} = ad - bc \tag{1}$$

Every region is made of small squares, so **every area** is multiplied by the same factor.

## Compute

```python
print(f'det = {num(np.linalg.det(A), 2)}')
t = np.linspace(0, 2 * np.pi, 2001)
x, y = 3 * np.cos(t) + np.sin(t), np.cos(t) + 2 * np.sin(t)
area = (x[:-1] * y[1:] - x[1:] * y[:-1]).sum() / 2
print(f'image of the unit disc: {num(area)}, that is {num(area / np.pi)} times pi')
```

```text
det = 5
image of the unit disc: 15.7079, that is 5 times pi
```

## Check

```python
base1 = np.linalg.norm(A[:, 0])
height = abs(A[0, 1] * (-1) + A[1, 1] * 3) / base1
print(f'base {num(base1)} times height {num(height)} = {num(base1 * height)}')
check(abs(base1 * height - 5) < 1e-12 and abs(np.linalg.det(A) - 5) < 1e-12 and abs(area / np.pi - 5) < 1e-4, '5')
```

```text
base 3.1623 times height 1.5811 = 5
```

### Answer

By 5.

## Limits

The determinant measures area or volume, not length: a matrix can keep areas and stretch enormously in one direction.

## Exercises

1. What is the area factor of a shear?
2. Of $2I$ in the plane?

### Solutions

1. 1.
2. 4.

## Summary

- $\lvert\det A\rvert$ is the factor on areas and volumes.
