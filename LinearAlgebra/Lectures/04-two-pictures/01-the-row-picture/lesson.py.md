# 4.1 The row picture: where lines meet

**Question.** Which numbers $x$ and $y$ satisfy both $2x - y = 1$ and $x + y = 5$?

**You need:** the equation of a line, the dot product (1.5). **You get:** the first of the two pictures of a linear system: every equation is a line, and the solution is where the lines meet.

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
```

```python
x = np.linspace(-1, 5)

plt.figure()
plt.plot(x, 2 * x - 1, color=BLUE, linewidth=2, label='2x - y = 1')
plt.plot(x, 5 - x, color=ORANGE, linewidth=2, label='x + y = 5')
plt.plot([2], [3], 'o', color=BLACK, markersize=9, label='both')
plt.grid(True); plt.axis('equal'); plt.xlim(-1, 5); plt.ylim(-1, 7); plt.legend(loc='upper left')
plt.xlabel('x'); plt.ylabel('y')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

| Symbol | Meaning |
|---|---|
| $(x, y)$ | one point of the plane: a candidate solution |
| one equation | the set of the points that satisfy it: a line |
| $a = (a_1, a_2)$ | the coefficients of one equation: a **row** |

## Equations

$$\begin{aligned} 2x - y &= 1 \\ x + y &= 5 \end{aligned} \tag{1}$$

Each row is a dot product of the coefficients with the unknown point $p = (x, y)$:

$$a \cdot p = b \tag{2}$$

The points that satisfy (2) form a line **at right angles to** $a$: moving from one solution $p$ to another $p'$ gives $a \cdot (p' - p) = 0$.

Adding the two equations removes $y$: $3x = 6$, so $x = 2$, and then $y = 5 - x = 3$.

## Compute

Draw each row of coefficients as an arrow, starting at the solution, over its own line:

```python
plt.figure()
plt.plot(x, 2 * x - 1, color=BLUE, linewidth=1.5)
plt.plot(x, 5 - x, color=ORANGE, linewidth=1.5)
arrow((2, -1), BLUE, start=(2, 3), label='row 1: (2, -1)')
arrow((1, 1), ORANGE, start=(2, 3), label='row 2: (1, 1)')
plt.grid(True); plt.axis('equal'); plt.xlim(-1, 6); plt.ylim(0, 6); plt.legend(loc='upper left')
plt.show()

A = np.array([[2, -1],
              [1,  1]])
b = np.array([1, 5])
p = np.linalg.solve(A, b)
print('solution: ' + show(p, 4))
```

![Figure 2](lesson.py_images/cell-005-1.png)

```text
solution: [2 3]
```

Each arrow is at right angles to the line of its own colour.

## Check

Put the solution back into both equations:

```python
for i in range(2):
    print(f'row {i + 1}: {num(A[i] @ p)} should be {b[i]}')
check(np.linalg.norm(A @ p - b) < 1e-12, 'A p = b')
```

```text
row 1: 1 should be 1
row 2: 5 should be 5
```

### Answer

$x = 2$ and $y = 3$: the only point on both lines.

## Limits

Two lines need not meet in one point. Parallel lines never meet, and the system has no solution. Two equations of the same line meet everywhere, and there are infinitely many (4.4). Lines that are almost parallel meet, but the meeting point moves a lot when a number changes a little (4.8).

## Exercises

1. Where do $x + 2y = 4$ and $x - y = 1$ meet?
2. Change the second equation of (1) so that there is no solution.
3. Which arrow is at right angles to the line $3x - 4y = 12$?

### Solutions

1. Subtracting, $3y = 3$: $y = 1$, $x = 2$.
2. Any line parallel to the first, such as $2x - y = 4$.
3. $(3, -4)$, the row of its coefficients.

## Summary

- One equation in two unknowns is a line.
- Its coefficients are an arrow at right angles to the line.
- Solving the system is finding the common point.
- The same numbers have a second picture, by columns (4.2).
