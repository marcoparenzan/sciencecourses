# 4.2 The column picture: how much of each arrow

**Question.** We have two arrows, $(2, 1)$ and $(-1, 1)$. How much of each must we take to arrive exactly at $(1, 5)$?

**You need:** linear combinations (1.3), the columns of a matrix (2.1), the row picture (4.1). **You get:** the second picture of a linear system, the one that still works in a thousand dimensions.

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
```

```python
a1, a2, b = np.array([2, 1]), np.array([-1, 1]), np.array([1, 5])

plt.figure()
arrow(a1, BLUE, label='column 1')
arrow(a2, ORANGE, label='column 2')
arrow(b, BLACK, label='b')
plt.grid(True); plt.axis('equal'); plt.xlim(-4, 6); plt.ylim(-1, 6); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

| Symbol | Meaning |
|---|---|
| $a_1, a_2$ | the columns of $A$: two arrows we may stretch |
| $x, y$ | how much of each: the unknowns |
| $b$ | the target |

## Equations

The two equations of 4.1 are one equation between arrows:

$$x \begin{bmatrix}2\\1\end{bmatrix} + y \begin{bmatrix}-1\\1\end{bmatrix} = \begin{bmatrix}1\\5\end{bmatrix} \tag{1}$$

Read it line by line and you get $2x - y = 1$ and $x + y = 5$ again. In short:

$$x\,a_1 + y\,a_2 = b \quad\Longleftrightarrow\quad A \begin{bmatrix}x\\y\end{bmatrix} = b \tag{2}$$

**Solving $Ax = b$ is finding the combination of the columns that gives $b$.**

## Compute

```python
A = np.column_stack([a1, a2])
c = np.linalg.solve(A, b)
print('A =\n' + showm(A))
print('weights: ' + show(c, 4))

plt.figure()
transformed_grid(A, extent=4, color='#d0d0d0')
first = c[0] * a1
arrow(first, BLUE, label='2 × column 1')
arrow(c[1] * a2, ORANGE, start=first, label='3 × column 2')
arrow(b, BLACK, label='b')
plt.axis('equal'); plt.xlim(-3, 6); plt.ylim(-1, 7); plt.legend(loc='upper left')
plt.show()
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
A =
[ 2  -1 ]
[ 1   1 ]
weights: [2 3]
```

The columns draw a slanted grid. The solution is the address of $b$ on that grid: 2 along blue, 3 along orange. The picture is the one of lesson 2.1, read backwards: there we knew the address and looked for the point.

## Check

Without solving again, add the two stretched arrows:

```python
total = 2 * a1 + 3 * a2
print('2 a1 + 3 a2 = ' + show(total, 4))
check(np.linalg.norm(total - b) < 1e-12, 'the combination reaches b')
```

```text
2 a1 + 3 a2 = [1 5]
```

### Answer

Two of the first arrow and three of the second: the same $x = 2$, $y = 3$ that the lines of 4.1 gave as a meeting point.

## Limits

If the two columns lie on one line, their combinations fill only that line. Then $b$ is reachable only when it is on the line, and in that case in infinitely many ways (4.5). The column space (7.1) is this idea in general.

## Exercises

1. Write $(3, 3)$ as a combination of $(1, 0)$ and $(1, 1)$.
2. For which numbers $t$ can $(t, 6)$ be reached with the columns $(1, 2)$ and $(2, 4)$?
3. What are the weights when $b$ equals the second column?

### Solutions

1. $0\cdot(1,0) + 3\cdot(1,1)$.
2. Both columns are on the line of $(1, 2)$, so only $t = 3$.
3. $x = 0$, $y = 1$.

## Summary

- A system is one equation between arrows.
- The unknowns are the weights of the columns.
- A solution exists when $b$ is a combination of the columns.
