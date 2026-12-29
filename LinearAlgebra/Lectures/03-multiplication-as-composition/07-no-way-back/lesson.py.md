# 3.7 When there is no way back

**Question.** Can the movement $\begin{bmatrix}2&1\\4&2\end{bmatrix}$ be undone?

**You need:** 3.6. **You get:** three equivalent signs that a matrix is singular.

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
A = np.array([[2, 1], [4, 2]])

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(np.eye(2), extent=2); arrow([1, 0], BLUE); arrow([0, 2], ORANGE); plt.axis('equal'); plt.xlim(-4, 4); plt.ylim(-4, 4); plt.title('two different arrows')
plt.subplot(1, 2, 2); transformed_grid(A, extent=2); arrow(A @ [1, 0], BLUE, width=5); arrow(A @ [0, 2], ORANGE); plt.axis('equal'); plt.title('one image')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The whole grid is squeezed onto one line, and the blue and orange arrows land on the same place.

## Equations

If $Au = Av$ with $u \neq v$, no matrix can know where to send the point back. Then $w = u - v \neq 0$ with

$$Aw = 0 \tag{1}$$

For a square matrix these say the same thing:

| Sign | Meaning |
|---|---|
| $Aw = 0$ for some $w \neq 0$ | a direction is flattened |
| the columns are dependent | they fill less than the whole space |
| $\det A = 0$ | areas become zero (11.1) |

Such a matrix is **singular**.

## Compute

```python
print('A (1, 0) = ' + show(A @ [1, 0]) + ', A (0, 2) = ' + show(A @ [0, 2]))
print('flattened direction:\n' + showm(special_solutions(A)))
print(f'rank {np.linalg.matrix_rank(A)}, determinant {num(np.linalg.det(A))}')
try:
    np.linalg.inv(A)
    print('inverted')
except np.linalg.LinAlgError:
    print('Inverse: the matrix is singular')
```

```text
A (1, 0) = [2.0000 4.0000], A (0, 2) = [2.0000 4.0000]
flattened direction:
[ -0.5 ]
[    1 ]
rank 1, determinant 0
Inverse: the matrix is singular
```

## Check

```python
w = special_solutions(A)[:, 0]
check(np.linalg.norm(A @ w) < 1e-12 and np.linalg.norm(w) > 0, 'A w = 0')
check(np.array_equal(A @ [1, 0], A @ [0, 2]), 'same image')
print('singular')
```

```text
singular
```

### Answer

No: different points have the same image.

## Limits

On a computer a matrix is rarely exactly singular. $\begin{bmatrix}2&1\\4&2.000001\end{bmatrix}$ has an inverse with huge entries, and it magnifies errors (4.8, 17.8).

## Exercises

1. Is $\begin{bmatrix}1&2\\3&4\end{bmatrix}$ singular?
2. Can a projection other than $I$ be inverted?

### Solutions

1. No: $\det = -2$.
2. No: it sends some direction to zero.

## Summary

- Singular: flattens something, so cannot be undone.
- Signs: a non-zero solution of $Aw = 0$, dependent columns, zero determinant.
