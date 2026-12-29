# 7.2 The null space: what is sent to zero

**Question.** Which vectors does the same matrix $A$ send to zero?

**You need:** 7.1. **You get:** the second subspace.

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
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
```

```python
A = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2]])
n = special_solutions(A)[:, 0]
plt.figure(figsize=(7, 6))
ax = space(2, 20, -65)

def segment(first, last, color, width, label=None):
    ax.plot([first[0], last[0]], [first[1], last[1]], [first[2], last[2]], color=color, linewidth=width, label=label)

segment(2 * n, -2 * n, BLACK, 2.5, 'sent to zero')
for p in (np.array([1, 0, 0]), np.array([0, 1, 0])):
    arrow3(ax, p, BLUE)
    segment(p + n, p - n, GRAY, 1)
ax.legend(loc='upper left'); ax.set_title('each grey line lands on one point')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$N(A) = \{\, x : Ax = 0 \,\} \tag{1}$$

It is a subspace of $\mathbb{R}^n$, the input side. Adding one of its elements does not change the output:

$$A(x + n) = Ax \tag{2}$$

## Compute

```python
print('null space:\n' + showm(special_solutions(A)))
for t in (-1.0, 0, 2):
    x = np.array([1, 0, 0]) + t * n
    print(f'A {show(x, 0)} = {show(A @ x, 0)}')
```

```text
null space:
[ -1 ]
[ -1 ]
[  1 ]
A [2 1 -1] = [1 0 1]
A [1 0 0] = [1 0 1]
A [-1 -2 2] = [1 0 1]
```

## Check

```python
check(np.linalg.norm(A @ n) < 1e-12, 'A n = 0')
check(np.array_equal(n, [-1, -1, 1]), '(-1, -1, 1)')
print(f'dimensions: {np.linalg.matrix_rank(A)} + {special_solutions(A).shape[1]} = 3')
```

```text
dimensions: 2 + 1 = 3
```

### Answer

The multiples of $(-1,-1,1)$: a line.

## Limits

$N(A)$ lives where $x$ lives, $C(A)$ where $b$ lives. For a non-square matrix these are spaces of different sizes.

## Exercises

1. What is $N(A)$ for an invertible $A$?
2. Is $\{x : Ax = b\}$, with $b \ne 0$, a subspace?

### Solutions

1. $\{0\}$.
2. No: it does not contain 0.

## Summary

- $N(A)$: the directions that $A$ flattens.
- Solutions of $Ax = b$ come in families that differ by elements of $N(A)$.
