# 2.6 Projections that flatten

**Question.** The sun shines at right angles onto the line $y = x$. Where is the shadow of the point $(3, 1)$?

**You need:** 1.5, 2.1. **You get:** a matrix that loses information, and recognises itself when repeated.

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
P = np.array([[0.5, 0.5], [0.5, 0.5]])

plt.figure()
plt.plot([-3, 4], [-3, 4], '--', color=BLACK, linewidth=1, label='y = x')
rng = np.random.default_rng(4)
for i in range(25):
    v = np.array([6 * rng.random() - 2, 6 * rng.random() - 2])
    s = P @ v
    plt.plot([v[0], s[0]], [v[1], s[1]], color=GRAY, linewidth=0.8)
    plt.plot([v[0]], [v[1]], 'o', color=GRAY, markersize=4)
arrow([3, 1], ORANGE, '(3, 1)')
arrow(P @ [3, 1], BLUE, 'shadow', width=3)
plt.axis('equal'); plt.xlim(-3, 5); plt.ylim(-3, 5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Every point falls onto the line. The plane becomes a line.

## Equations

With $u$ a unit vector along the line, the shadow is $(u\cdot v)\,u$ (1.5). Its columns are the shadows of the basis arrows:

$$P = \begin{bmatrix} u_1 u_1 & u_1 u_2 \\ u_2 u_1 & u_2 u_2 \end{bmatrix} \tag{1}$$

For $y = x$, $u = (1,1)/\sqrt2$ and every entry is $1/2$. A point already on the line does not move, so

$$P^2 = P \tag{2}$$

## Compute

```python
print('shadow of (3, 1): ' + show(P @ [3, 1]))
print('P P =\n' + showm(P @ P))
print('sent to zero:\n' + showm(special_solutions(P)))
print(f'rank {np.linalg.matrix_rank(P)}, determinant {num(np.linalg.det(P))}')
```

```text
shadow of (3, 1): [2.0000 2.0000]
P P =
[ 0.5  0.5 ]
[ 0.5  0.5 ]
sent to zero:
[ -1 ]
[  1 ]
rank 1, determinant 0
```

## Check

Many points share one shadow, so no matrix can undo the projection:

```python
for v in [[3, 1], [1, 3], [2, 2], [4, 0]]:
    print(f'{show(v)} -> {show(P @ v)}')
check(np.array_equal(P @ [3, 1], P @ [1, 3]), 'two points, one shadow')
```

```text
[3.0000 1.0000] -> [2.0000 2.0000]
[1.0000 3.0000] -> [2.0000 2.0000]
[2.0000 2.0000] -> [2.0000 2.0000]
[4.0000 0.0000] -> [2.0000 2.0000]
```

### Answer

At $(2, 2)$.

## Limits

This is the **perpendicular** projection. Oblique projections also satisfy $P^2 = P$, along slanted rays (9.5 tells them apart).

## Exercises

1. Write the projection onto the $x$ axis.
2. What does it send to zero?

### Solutions

1. $\begin{bmatrix}1&0\\0&0\end{bmatrix}$.
2. The whole $y$ axis.

## Summary

- A projection flattens space onto a smaller set.
- Doing it twice changes nothing: $P^2 = P$.
- It cannot be inverted.
