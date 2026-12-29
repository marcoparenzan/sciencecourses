# 6.5 Basis

**Question.** Is $\{(1,1), (1,-1)\}$ a basis of the plane? Is it still one with $(1,0)$ added?

**You need:** 6.3, 6.4. **You get:** sets that are just large enough.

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
B = np.array([[1, 1], [1, -1]])
plt.figure()
transformed_grid(B, extent=4, color='#d0d0d0')
arrow(B[:, 0], BLUE, label='b1'); arrow(B[:, 1], ORANGE, label='b2')
arrow((1, 0), GRAY, label='(1, 0), redundant')
plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A **basis** is a set that is independent **and** spans the space. Then every vector has one and only one set of coordinates: two different sets would subtract to a non-trivial combination giving zero.

| | spans | independent |
|---|---|---|
| too few | no | maybe |
| basis | yes | yes |
| too many | maybe | no |

## Compute

```python
third = np.linalg.solve(B, [1, 0])
print(f'rank of the pair: {np.linalg.matrix_rank(B)}')
print('(1, 0) = ' + show(third) + ' in b1, b2')
three = np.column_stack([[1, 1], [1, -1], [1, 0]])
print('free combinations of the three:\n' + showm(special_solutions(three)))
```

```text
rank of the pair: 2
(1, 0) = [0.5000 0.5000] in b1, b2
free combinations of the three:
[ -0.5 ]
[ -0.5 ]
[    1 ]
```

## Check

With the redundant arrow, coordinates are no longer unique:

```python
n = special_solutions(three)[:, 0]
first = np.array([0.5, 0.5, 0])
second = first + n
print(f'{show(first)} and {show(second)} give {show(three @ first)} and {show(three @ second)}')
check(np.linalg.matrix_rank(B) == 2 and np.linalg.norm(three @ first - three @ second) < 1e-12, 'two sets of weights')
```

```text
[0.5000 0.5000 0.0000] and [0.0000 0.0000 1.0000] give [1.0000 0.0000] and [1.0000 0.0000]
```

### Answer

The pair is a basis. With $(1,0)$ added it still spans but is no longer independent: not a basis.

## Limits

A space has infinitely many bases. Choosing a good one is half of linear algebra (part 8).

## Exercises

1. Give a basis of the line $y = 3x$.
2. And of the plane $x + y + z = 0$.

### Solutions

1. $\{(1,3)\}$.
2. $\{(-1,1,0), (-1,0,1)\}$.

## Summary

- Basis: independent and spanning.
- Coordinates in a basis are unique.
