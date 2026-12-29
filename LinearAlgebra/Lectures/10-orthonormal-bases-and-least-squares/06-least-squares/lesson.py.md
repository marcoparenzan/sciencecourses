# 10.6 When there is no solution: least squares

**Question.** Which line $y = c + dx$ best fits the points $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$?

**You need:** 9.4. **You get:** the best answer to an impossible system.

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
```

```python
x, y = np.array([0, 1, 2, 3]), np.array([1, 3, 4, 4])
A = np.column_stack([np.ones(4), x])
c = np.linalg.solve(A.T @ A, A.T @ y)
plt.figure()
t = np.linspace(-0.5, 3.5)
plt.plot(t, c[0] + c[1] * t, color=BLUE, linewidth=2, label='best line')
for i in range(4):
    plt.plot([x[i], x[i]], [y[i], c[0] + c[1] * x[i]], color=ORANGE, linewidth=2)
plt.plot(x, y, 'o', color=BLACK, markersize=8, label='data')
plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Four equations $c + d x_i = y_i$ in two unknowns: no solution. Minimise the sum of squares of the **residuals**:

$$\lVert A\hat x - y\rVert^2 = \sum_i (c + d x_i - y_i)^2 \tag{1}$$

The minimum solves $A^\mathsf{T}A\hat x = A^\mathsf{T}y$.

## Compute

```python
print('A^T A =\n' + showm(A.T @ A))
print(f'c = {num(c[0])}, d = {num(c[1])}')
residual = y - A @ c
print(f'residuals {show(residual, 2)}, sum of squares {num(residual @ residual)}')
```

```text
A^T A =
[ 4   6 ]
[ 6  14 ]
c = 1.5, d = 1
residuals [-0.5 0.5 0.5 -0.5], sum of squares 1
```

## Check

Any nearby line does worse:

```python
def loss(a, b):
    return ((a + b * x - y) ** 2).sum()

for da, db in ((0.1, 0.0), (-0.1, 0), (0, 0.1), (0, -0.1)):
    check(loss(c[0] + da, c[1] + db) > loss(c[0], c[1]), 'worse')
check(abs(c[0] - 1.5) < 1e-12 and abs(c[1] - 1) < 1e-12 and abs(loss(1.5, 1) - 1) < 1e-12, 'y = 1.5 + x')
print('minimum')
```

```text
minimum
```

### Answer

$y = 1.5 + x$, with a sum of squared residuals of 1.

## Limits

Squares give much weight to outliers, and only vertical errors are counted here.

## Exercises

1. What best constant fits the same data?
2. What do the residuals of a line with intercept sum to?

### Solutions

1. The mean, 3.
2. Zero: they are orthogonal to the column of ones.

## Summary

- No solution: project $b$ onto the column space.
