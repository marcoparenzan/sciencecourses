# 4.4 One solution, none, or infinitely many

**Question.** Can a linear system have exactly two solutions?

**You need:** 4.1, 4.2. **You get:** the only three possibilities.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def rref(A):
    """The reduced row echelon form of A and the numbers of its pivot columns."""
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
    R[np.abs(R) < 1e-12] = 0
    return R, pivots
```

```python
t = np.linspace(-1, 4)

def panel(k, second, title):
    plt.subplot(1, 3, k)
    plt.plot(t, 2 - t, color=BLUE, linewidth=4)
    plt.plot(t, second, color=ORANGE, linewidth=2)
    plt.grid(True); plt.axis('equal'); plt.xlim(-1, 4); plt.ylim(-2, 4); plt.title(title)

plt.figure(figsize=(12, 4))
panel(1, t, 'one')
panel(2, 2.5 - t, 'none')
panel(3, 2 - t, 'infinitely many')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Blue is $x + y = 2$ in all three. The orange line crosses it, runs beside it, or lies on it.

## Equations

Suppose $u$ and $v$ both solve $Ax = b$. Then for every $t$

$$A\big(u + t(v - u)\big) = b + t(b - b) = b \tag{1}$$

So **two solutions give a whole line of them**. A linear system has 0, 1 or infinitely many solutions.

## Compute

The reduced row echelon form of $[A \mid b]$ tells which case we are in: a pivot in the last column means $0 = 1$.

```python
def classify(A, b):
    R, pivots = rref(np.column_stack([A, b]))
    verdict = 'none' if 2 in pivots else 'one' if len(pivots) == 2 else 'infinitely many'
    print(showm(R) + '  -> ' + verdict)

classify([[1, 1], [-1, 1]], [2, 0])
classify([[1, 1], [2, 2]], [2, 5])
classify([[1, 1], [2, 2]], [2, 4])
```

```text
[ 1  0  1 ]
[ 0  1  1 ]  -> one
[ 1  1  0 ]
[ 0  0  1 ]  -> none
[ 1  1  2 ]
[ 0  0  0 ]  -> infinitely many
```

## Check

Two solutions of the third system, and the line through them:

```python
M = np.array([[1, 1], [2, 2]])
u, v = np.array([2, 0]), np.array([0, 2])
for s in (-3.0, 0.5, 7):
    p = u + s * (v - u)
    print(f'{show(p)} gives {show(M @ p)}')
    check(np.array_equal(M @ p, [2, 4]), 'still a solution')
```

```text
[8.0000 -6.0000] gives [2.0000 4.0000]
[1.0000 1.0000] gives [2.0000 4.0000]
[-12.0000 14.0000] gives [2.0000 4.0000]
```

### Answer

No. With two, every point of the line through them solves it too.

## Limits

This is special to linear equations: $x^2 = 4$ has exactly two solutions.

## Exercises

1. How many solutions has $x + y + z = 1$, $x + y + z = 2$?
2. Can $Ax = 0$ have none?

### Solutions

1. None: two parallel planes.
2. No: $x = 0$ always solves it.

## Summary

- 0, 1 or infinitely many.
- A pivot in the column of $b$: none. A free unknown: infinitely many.
