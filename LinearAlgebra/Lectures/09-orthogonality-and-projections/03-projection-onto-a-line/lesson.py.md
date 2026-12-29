# 9.3 Projection onto a line

**Question.** Which multiple of $a = (1,2,2)$ is closest to $b = (1,1,1)$, and how far is it?

**You need:** 1.5, 9.2. **You get:** the projection matrix of a line.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
a, b = np.array([1, 2, 2]), np.array([1, 1, 1])
xhat = (a @ b) / (a @ a)
p = xhat * a
plt.figure(figsize=(7, 6))
ax = space(1.6, 18, -20)
ax.plot([-1, 1.5], [-2, 3], [-2, 3], color=GRAY, linewidth=1)
arrow3(ax, b, BLACK, label='b'); arrow3(ax, p, BLUE, label='p')
ax.quiver(p[0], p[1], p[2], b[0] - p[0], b[1] - p[1], b[2] - p[2], color=ORANGE, label='e = b - p', linewidth=2)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The error $e = b - \hat x a$ is shortest when it is at right angles to $a$: $a \cdot (b - \hat x a) = 0$, so

$$\hat x = \frac{a^\mathsf{T}b}{a^\mathsf{T}a}, \qquad p = \hat x\,a = P b, \qquad P = \frac{a a^\mathsf{T}}{a^\mathsf{T}a} \tag{1}$$

## Compute

```python
P = np.outer(a, a) / (a @ a)
print(f'x = {num(xhat)}')
print('9 P =\n' + showm(9 * P))
e = b - p
print(f'distance = {num(np.linalg.norm(e))}')
```

```text
x = 0.5556
9 P =
[ 1  2  2 ]
[ 2  4  4 ]
[ 2  4  4 ]
distance = 0.4714
```

## Check

No other multiple is closer:

```python
def distance(t):
    return np.linalg.norm(b - t * a)

for t in (xhat - 0.1, xhat, xhat + 0.1):
    print(f't = {num(t, 3)}: {num(distance(t))}')
check(distance(xhat) < distance(xhat - 1e-3) and distance(xhat) < distance(xhat + 1e-3), 'minimum')
check(abs(xhat - 5.0 / 9) < 1e-12 and abs(np.linalg.norm(e) - np.sqrt(2) / 3) < 1e-12, '5/9 and sqrt(2)/3')
```

```text
t = 0.456: 0.5588
t = 0.556: 0.4714
t = 0.656: 0.5588
```

### Answer

$\tfrac59 a$, at distance $\sqrt2/3 \approx 0.471$.

## Limits

The formula needs $a \neq 0$. The matrix depends only on the line, not on the length of $a$.

## Exercises

1. Project $(3,4)$ onto $(1,0)$.
2. What is the rank of $P$?

### Solutions

1. $(3,0)$.
2. 1.

## Summary

- Closest point: make the error perpendicular.
- $P = aa^\mathsf{T}/a^\mathsf{T}a$.
