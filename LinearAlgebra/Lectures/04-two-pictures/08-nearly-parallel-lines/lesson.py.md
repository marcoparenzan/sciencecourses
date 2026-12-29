# 4.8 Nearly parallel lines: small errors, large changes

**Question.** We change one number of a system by $0.001$. Can the solution jump from $(1, 1)$ to $(0, 2)$?

**You need:** 4.1. **You get:** what an ill-conditioned system is.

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
t = np.linspace(-1, 3)
plt.figure()
plt.plot(t, 2 - t, color=BLUE, linewidth=1.5, label='x + y = 2')
plt.plot(t, (2.001 - t) / 1.001, color=ORANGE, linewidth=1.5, label='x + 1.001 y = 2.001')
plt.plot(t, (2.002 - t) / 1.001, color=GREEN, linewidth=1.5, label='x + 1.001 y = 2.002')
plt.plot([1, 0], [1, 2], 'o', color=BLACK)
plt.grid(True); plt.legend(loc='upper right'); plt.title('three lines that look like one')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The lines are so close to parallel that the eye cannot separate them, yet they meet far apart.

## Equations

$$\begin{bmatrix}1&1\\1&1.001\end{bmatrix} x = \begin{bmatrix}2\\ b_2\end{bmatrix} \tag{1}$$

Subtracting the rows, $0.001\,y = b_2 - 2$: the error in $b_2$ is divided by $0.001$, that is multiplied by **1000**.

## Compute

```python
def scientific(value):
    mantissa, exponent = f'{value:.2E}'.split('E')
    return f'{mantissa}E{int(exponent):+04d}'

A = np.array([[1, 1], [1, 1.001]])
x1 = np.linalg.solve(A, [2, 2.001])
x2 = np.linalg.solve(A, [2, 2.002])
print('b2 = 2.001: ' + show(x1, 4))
print('b2 = 2.002: ' + show(x2, 4))
relative_b = 0.001 / np.linalg.norm([2, 2.001])
relative_x = np.linalg.norm(x2 - x1) / np.linalg.norm(x1)
print(f'relative change of b {scientific(relative_b)}, of x {scientific(relative_x)}: {relative_x / relative_b:.0f} times larger')
```

```text
b2 = 2.001: [1 1]
b2 = 2.002: [0 2]
relative change of b 3.53E-004, of x 1.00E+000: 2829 times larger
```

## Check

```python
check(abs(x1[0] - 1) < 1e-9 and abs(x2[0]) < 1e-9 and abs(x2[1] - 2) < 1e-9, 'the two solutions')
print(f'determinant {num(np.linalg.det(A))}')
```

```text
determinant 0.001
```

### Answer

Yes. The change of the solution is about 2800 times larger, in relative terms, than the change of the data.

## Limits

A small determinant alone is not the sign: $0.001\,I$ has a tiny determinant and behaves perfectly. The right measure is the condition number (17.8).

## Exercises

1. What would the factor be with $1.000001$ in place of $1.001$?
2. Are perpendicular lines sensitive?

### Solutions

1. About a thousand times worse.
2. No: errors are not amplified.

## Summary

- Nearly parallel rows, or columns, make the solution sensitive.
- The trouble is in the problem, not in the method of solving.
