# 8.1 The same arrow, other numbers

**Question.** Anna describes positions with steps to the right and up. Bruno uses steps along $b_1 = (2, 1)$ and $b_2 = (-1, 1)$. Anna calls a point $(1, 5)$. What does Bruno call it?

**You need:** the columns of a matrix (2.1), the column picture (4.2). **You get:** the difference between an arrow and its coordinates.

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
b1, b2, v = np.array([2, 1]), np.array([-1, 1]), np.array([1, 5])
B = np.column_stack([b1, b2])

plt.figure(figsize=(9, 4.6))
plt.subplot(1, 2, 1)
transformed_grid(np.eye(2), extent=6, color='#d0d0d0')
arrow((1, 0), BLUE); arrow((0, 1), ORANGE); arrow(v, BLACK)
plt.axis('equal'); plt.xlim(-3, 5); plt.ylim(-1, 7); plt.title("Anna's grid")

plt.subplot(1, 2, 2)
transformed_grid(B, extent=5, color='#d0d0d0')
arrow(b1, BLUE); arrow(b2, ORANGE); arrow(v, BLACK)
plt.axis('equal'); plt.xlim(-3, 5); plt.ylim(-1, 7); plt.title("Bruno's grid")
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The black arrow is the same in the two panels. Only the grid under it is different, and the numbers that we read are the grid's.

| Symbol | Meaning |
|---|---|
| $v$ | the arrow |
| $b_1, b_2$ | a basis: two arrows not on one line |
| $B$ | the matrix whose columns are $b_1, b_2$ |
| $[v]_B$ | the coordinates of $v$ in the basis $B$ |

## Equations

The coordinates of $v$ in the basis $B$ are the two numbers $c_1, c_2$ with

$$v = c_1 b_1 + c_2 b_2 \tag{1}$$

In matrix form, with $[v]_B = (c_1, c_2)$:

$$v = B\,[v]_B \tag{2}$$

So $B$ translates **from Bruno's numbers to Anna's**. The other way needs the inverse:

$$[v]_B = B^{-1} v \tag{3}$$

In practice we do not build $B^{-1}$: we solve the system (2).

## Compute

```python
c = np.linalg.solve(B, v)
print('B =\n' + showm(B))
print("Bruno's coordinates: " + show(c, 4))
print('B^-1 =\n' + showm(np.linalg.inv(B)))
```

```text
B =
[ 2  -1 ]
[ 1   1 ]
Bruno's coordinates: [2 3]
B^-1 =
[  0.3333  0.3333 ]
[ -0.3333  0.6667 ]
```

Bruno walks 2 steps of $b_1$ and 3 of $b_2$:

```python
plt.figure()
transformed_grid(B, extent=5, color='#d0d0d0')
arrow(c[0] * b1, BLUE, label='2 b1')
arrow(c[1] * b2, ORANGE, start=c[0] * b1, label='3 b2')
arrow(v, BLACK, label='v')
plt.axis('equal'); plt.xlim(-3, 6); plt.ylim(-1, 7); plt.legend(loc='upper left')
plt.show()
```

![Figure 2](lesson.py_images/cell-007-1.png)

## Check

Translate forward and back, for this arrow and for any other:

```python
print('B c = ' + show(B @ c, 4))
w = np.array([-4, 2.5])
back = B @ np.linalg.solve(B, w)
print('there and back: ' + show(back, 4))
check(np.linalg.norm(back - w) < 1e-12, 'B (B^-1 w) = w')
```

```text
B c = [1 5]
there and back: [-4 2.5]
```

### Answer

Bruno calls the point $(2, 3)$.

## Limits

The two arrows of a basis must not lie on one line: then $B$ has no inverse, some points have no coordinates and others have many. Arrows that are nearly on one line form a basis, but coordinates in it become large and sensitive to rounding (20.2).

## Exercises

1. What does Bruno call the point that Anna calls $(2, 1)$?
2. Bruno says $(1, 1)$. Where is it for Anna?
3. Are $(1, 2)$ and $(-2, -4)$ a basis of the plane?

### Solutions

1. $(1, 0)$: it is $b_1$ itself.
2. $b_1 + b_2 = (1, 2)$.
3. No: the second is $-2$ times the first.

## Summary

- An arrow does not depend on a basis; its coordinates do.
- $B$, whose columns are the basis, turns coordinates into the arrow.
- $B^{-1}$ turns the arrow into coordinates.
- Next: the change of basis matrix between any two bases (8.2).
