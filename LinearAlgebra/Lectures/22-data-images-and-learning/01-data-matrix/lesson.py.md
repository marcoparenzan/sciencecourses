# 22.1 A data set is a matrix

**Question.** Five students, three marks each: what are the two readings of the table?

**You need:** 4.1. **You get:** rows as points, columns as variables.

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
X = np.array([[8, 7, 6], [6, 6, 5], [9, 9, 8], [5, 4, 5], [7, 7, 6]])
plt.figure(figsize=(7, 6))
ax = space(10, 20, -55)
for row in X:
    ax.scatter([row[0]], [row[1]], [row[2]], s=60, color=BLUE)
ax.set_title('five students as points in the space of marks')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$X \in \mathbb{R}^{n\times p}: \quad \text{row } i = \text{one observation}, \quad \text{column } j = \text{one variable} \tag{1}$$

Rows: $n$ points in $\mathbb{R}^p$. Columns: $p$ arrows in $\mathbb{R}^n$. Centring subtracts the mean of each column.

## Compute

```python
means = X.mean(axis=0)
centred = X - means
print(f'means {show(means, 2)}')
print('centred =\n' + showm(centred))
print(f'rank {np.linalg.matrix_rank(centred)}')
```

```text
means [7 6.6 6]
centred =
[  1   0.4   0 ]
[ -1  -0.6  -1 ]
[  2   2.4   2 ]
[ -2  -2.6  -1 ]
[  0   0.4   0 ]
rank 3
```

## Check

```python
for j in range(3):
    check(abs(centred[:, j].sum()) < 1e-9, 'columns sum to zero')
print('centred data')
```

```text
centred data
```

### Answer

As five points in the space of subjects, or as three arrows in the space of students.

## Limits

The marks are invented. Variables in different units need rescaling before comparing.

## Exercises

1. Largest possible rank after centring $n$ points?
2. What does an angle between centred columns measure?

### Solutions

1. $\min(n-1, p)$.
2. Their correlation (22.2).

## Summary

- One table, two geometries.
