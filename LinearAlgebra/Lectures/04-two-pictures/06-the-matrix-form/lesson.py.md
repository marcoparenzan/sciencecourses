# 4.6 The matrix form Ax = b

**Question.** A café knows the totals of three orders. What does each item cost?

**You need:** 3.2, 4.2. **You get:** how to turn a problem into $Ax = b$, and what each part means.

## The picture

| Order | coffee | croissant | juice | total |
|---|---|---|---|---|
| 1 | 2 | 1 | 0 | 3.90 |
| 2 | 1 | 2 | 1 | 6.70 |
| 3 | 0 | 1 | 2 | 6.50 |

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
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
```

```python
A = np.array([[2, 1, 0], [1, 2, 1], [0, 1, 2]])
b = np.array([3.90, 6.70, 6.50])

plt.figure(figsize=(7, 6))
ax = space(3, 20, -50)
arrow3(ax, A[:, 0], BLUE, label='coffee')
arrow3(ax, A[:, 1], ORANGE, label='croissant')
arrow3(ax, A[:, 2], GREEN, label='juice')
ax.legend(loc='upper left'); ax.set_title('each item is an arrow: how much of it in each order')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A x = b \tag{1}$$

| Part | Here |
|---|---|
| $A$, $m \times n$ | what each order contains: $m$ equations |
| $x$, $n$ numbers | the unknown prices |
| $b$, $m$ numbers | the totals |

A row of (1) is one order. A column of $A$ is one item across all orders.

## Compute

```python
x = np.linalg.solve(A, b)
print(f'coffee {x[0]:.2f}, croissant {x[1]:.2f}, juice {x[2]:.2f}')
```

```text
coffee 1.20, croissant 1.50, juice 2.50
```

## Check

Recompute the bills, and price an order that was not used:

```python
print('bills: [' + ' '.join(f'{float(value):.2f}' for value in A @ x) + ']')
print(f'one of each: {x.sum():.2f}')
check(np.linalg.norm(A @ x - b) < 1e-12, 'bills agree')
check(np.linalg.norm(x - [1.20, 1.50, 2.50]) < 1e-12, 'the prices of the answer')
```

```text
bills: [3.90 6.70 6.50]
one of each: 5.20
```

### Answer

Coffee 1.20, croissant 1.50, juice 2.50.

## Limits

Real data carry errors, and there are usually more orders than items; then there is no exact solution and we look for the closest one (10.6).

## Exercises

1. What happens if order 3 is order 1 plus order 2?
2. How many orders are needed at least for three prices?

### Solutions

1. It adds no information: the matrix is singular.
2. Three, and independent ones.

## Summary

- Unknowns in $x$, what multiplies them in $A$, results in $b$.
- Rows are equations, columns are the contribution of each unknown.
