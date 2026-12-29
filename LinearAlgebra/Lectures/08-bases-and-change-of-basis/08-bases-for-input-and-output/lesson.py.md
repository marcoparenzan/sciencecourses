# 8.8 Different bases for input and output

**Question.** The map $\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}$ takes space to the plane. Is there a choice of bases that makes its matrix as simple as possible?

**You need:** 2.7, 7.2, 8.5. **You get:** the freedom of two bases.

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
A = np.array([[1, 0, 1], [0, 1, 1]])
n = special_solutions(A)[:, 0]

plt.figure(figsize=(7, 6))
ax = space(2, 22, -55)
arrow3(ax, [1, 0, 0], BLUE, label='v1')
arrow3(ax, [0, 1, 0], ORANGE, label='v2')
arrow3(ax, n, '#1b9e5a', label='v3, sent to zero')
ax.legend(loc='upper left'); ax.set_title('an input basis fitted to the map')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With the input basis $V$ and the output basis $W$, the matrix of the map is

$$M = W^{-1}AV \tag{1}$$

Choose $v_3$ in the null space, so its column is zero; choose $w_1 = Av_1$, $w_2 = Av_2$, so the first two columns are $(1,0)$ and $(0,1)$:

$$M = \begin{bmatrix}1&0&0\\0&1&0\end{bmatrix} \tag{2}$$

## Compute

```python
print('null direction: ' + show(n, 2))
V = np.column_stack([[1, 0, 0], [0, 1, 0], n])
W = np.column_stack([A @ [1, 0, 0], A @ [0, 1, 0]])
M = np.linalg.inv(W) @ (A @ V)
print(showm(M))
```

```text
null direction: [-1 -1 1]
[ 1  0  0 ]
[ 0  1  0 ]
```

## Check

```python
check(np.linalg.det(V) != 0, 'V is a basis')
check(np.array_equal(M, [[1, 0, 0], [0, 1, 0]]), 'identity and zeros')
print(f'rank of A: {np.linalg.matrix_rank(A)} = number of ones')
```

```text
rank of A: 2 = number of ones
```

### Answer

Yes: a 2×2 identity and a column of zeros. In general $I_r$ and zeros, with $r$ the rank.

## Limits

With free choice of both bases only the rank survives. Asking for **orthonormal** bases keeps more information: the singular values (17.3).

## Exercises

1. What is the simplest form of an invertible 3×3 matrix?
2. And of a projection of rank 1 in the plane, with two different bases?

### Solutions

1. $I$.
2. $\operatorname{diag}(1, 0)$.

## Summary

- Two spaces, two bases: $W^{-1}AV$.
- Fitted bases reduce any matrix to its rank.
