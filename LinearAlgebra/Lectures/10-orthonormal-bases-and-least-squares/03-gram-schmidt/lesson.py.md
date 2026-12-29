# 10.3 Gram-Schmidt

**Question.** Turn $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ into three orthonormal vectors spanning the same spaces, one at a time.

**You need:** 9.3, 10.1. **You get:** the construction of orthonormal bases.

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
a, b, c = np.array([1, 1, 0]), np.array([1, 0, 1]), np.array([0, 1, 1])

def unit(v):
    return v / np.linalg.norm(v)

def minus(v, q):
    return v - (q @ v) * q

q1 = unit(a)
q2 = unit(minus(b, q1))
q3 = unit(minus(minus(c, q1), q2))

plt.figure(figsize=(12, 5))
ax = space(1.3, 25, -35, (1, 2, 1)); arrow3(ax, a, BLUE); arrow3(ax, b, ORANGE); arrow3(ax, c, '#1b9e5a'); ax.set_title('before')
ax = space(1.3, 25, -35, (1, 2, 2)); arrow3(ax, q1, BLUE); arrow3(ax, q2, ORANGE); arrow3(ax, q3, '#1b9e5a'); ax.set_title('after')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Keep the first direction; from each next vector remove its shadows on those already made; rescale.

$$q_1 = \frac{a}{\lVert a\rVert}, \quad B = b - (q_1\cdot b)q_1, \quad C = c - (q_1\cdot c)q_1 - (q_2\cdot c)q_2 \tag{1}$$

## Compute

```python
print('q1 = ' + show(q1, 4))
print('q2 = ' + show(q2, 4))
print('q3 = ' + show(q3, 4))
```

```text
q1 = [0.7071 0.7071 0]
q2 = [0.4082 -0.4082 0.8165]
q3 = [-0.5774 0.5774 0.5774]
```

## Check

```python
Q = np.column_stack([q1, q2, q3])
QtQ = Q.T @ Q
print(showm(QtQ))
check(np.abs(QtQ - np.eye(3)).max() < 1e-12, 'orthonormal')
check(abs(q1[0] - 1 / np.sqrt(2)) < 1e-12 and abs(q2[2] - 2 / np.sqrt(6)) < 1e-12 and abs(q3[0] + 1 / np.sqrt(3)) < 1e-12, 'the values of the answer')
```

```text
[ 1  0  0 ]
[ 0  1  0 ]
[ 0  0  1 ]
```

### Answer

$q_1 = (1,1,0)/\sqrt2$, $q_2 = (1,-1,2)/\sqrt6$, $q_3 = (-1,1,1)/\sqrt3$.

## Limits

If a vector depends on the earlier ones, its remainder is zero and cannot be rescaled. In floating point the plain method can lose orthogonality (10.5).

## Exercises

1. Does the order of the input matter?
2. Apply it to $(1,0)$, $(1,1)$.

### Solutions

1. Yes: the result changes.
2. $(1,0)$, $(0,1)$.

## Summary

- Remove the shadows, normalise.
- $q_1..q_k$ span the same space as the first $k$ inputs.
