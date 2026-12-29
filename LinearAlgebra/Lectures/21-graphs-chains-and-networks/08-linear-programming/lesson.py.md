# 21.8 Linear programming: corners of a polytope

**Question.** Maximise $3x + 2y$ with $x + y \le 4$, $x \le 3$, $y \le 3$, $x, y \ge 0$.

**You need:** 4.1, 5.3. **You get:** optimisation over linear constraints.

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
```

```python
plt.figure(figsize=(7, 6))
plt.fill([0, 3, 3, 1, 0], [0, 0, 1, 3, 3], color=BLUE, alpha=0.25, label='allowed region')
s = np.linspace(-0.5, 4.5, 2)
for level in (3, 7, 11):
    plt.plot(s, (level - 3 * s) / 2, '--', color=GRAY)
plt.plot([3], [1], 'o', color=BLACK, markersize=10, label='optimum')
plt.xlim(-0.5, 4.5); plt.ylim(-0.5, 4); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\max c^\mathsf{T}x \quad \text{subject to} \quad Ax \le b \tag{1}$$

The allowed set is a polytope. A linear function reaches its maximum at a **corner**, where $n$ constraints are equalities: solve those $n$ equations.

## Compute

```python
A = np.array([[1, 1], [1, 0], [0, 1], [-1, 0], [0, -1]])
b = np.array([4, 3, 3, 0, 0])
corners = []
for i in range(5):
    for j in range(i + 1, 5):
        M = A[[i, j]]
        if abs(np.linalg.det(M)) < 1e-9:
            continue
        p = np.linalg.solve(M, b[[i, j]])
        if np.all(A @ p <= b + 1e-9):
            corners.append(p)
for p in corners:
    print(f'corner {show(p, 1)}: value {num(3 * p[0] + 2 * p[1], 1)}')
```

```text
corner [3 1]: value 11
corner [1 3]: value 9
corner [3 0]: value 9
corner [0 3]: value 6
corner [0 0]: value 0
```

## Check

```python
best = max(corners, key=lambda p: 3 * p[0] + 2 * p[1])
check(abs(best[0] - 3) < 1e-9 and abs(best[1] - 1) < 1e-9, '(3, 1)')
print('value 11')
```

```text
value 11
```

### Answer

At $(3, 1)$, with value 11.

## Limits

Trying all corners grows exponentially; the simplex method walks from corner to better corner.

## Exercises

1. What if the objective is $x + y$?
2. What if no point satisfies all constraints?

### Solutions

1. A whole edge is optimal.
2. The problem is infeasible.

## Summary

- Linear goals over linear limits end at corners.
