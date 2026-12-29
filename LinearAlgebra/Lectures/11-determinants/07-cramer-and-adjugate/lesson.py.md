# 11.7 Cramer's rule and the adjugate

**Question.** Solve $2x - y = 1$, $x + y = 5$ using areas only.

**You need:** 11.3, 4.2. **You get:** a formula for the solution.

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
a1, a2, b = np.array([2, 1]), np.array([-1, 1]), np.array([1, 5])
plt.figure(figsize=(10, 4.5))
plt.subplot(1, 2, 1); plt.fill([0, a1[0], a1[0] + a2[0], a2[0]], [0, a1[1], a1[1] + a2[1], a2[1]], color=BLUE, alpha=0.4); arrow(a1, BLUE); arrow(a2, ORANGE); plt.axis('equal'); plt.grid(True); plt.xlim(-2, 4); plt.ylim(-1, 6); plt.title('on a1, a2: area 3')
plt.subplot(1, 2, 2); plt.fill([0, b[0], b[0] + a2[0], a2[0]], [0, b[1], b[1] + a2[1], a2[1]], color=ORANGE, alpha=0.4); arrow(b, BLACK); arrow(a2, ORANGE); plt.axis('equal'); plt.grid(True); plt.xlim(-2, 4); plt.ylim(-1, 7); plt.title('on b, a2: area 6')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Since $b = x a_1 + y a_2$, linearity gives $\det[b\;a_2] = x\det[a_1\;a_2]$: the term with $a_2$ twice vanishes. So

$$x = \frac{\det[b\;a_2]}{\det A}, \qquad y = \frac{\det[a_1\;b]}{\det A} \tag{1}$$

The same idea gives $A^{-1} = \operatorname{adj}(A)/\det A$, the adjugate being the transposed matrix of cofactors.

## Compute

```python
def D(u, v):
    return u[0] * v[1] - u[1] * v[0]

x, y = D(b, a2) / D(a1, a2), D(a1, b) / D(a1, a2)
print(f'areas {D(a1, a2)}, {D(b, a2)}, {D(a1, b)}: x = {num(x)}, y = {num(y)}')
```

```text
areas 3, 6, 9: x = 2, y = 3
```

## Check

```python
s = np.linalg.solve(np.column_stack([a1, a2]), b)
print('Solve: ' + show(s, 4))
check(x == 2 and y == 3 and np.linalg.norm(s - [2, 3]) < 1e-12, '(2, 3)')
```

```text
Solve: [2 3]
```

### Answer

$x = 6/3 = 2$, $y = 9/3 = 3$.

## Limits

Cramer's rule is for theory and for 2×2 or 3×3 by hand. For larger systems it is far slower and less accurate than elimination.

## Exercises

1. What does (1) say when $\det A = 0$?
2. Write the adjugate of $\begin{bmatrix}a&b\\c&d\end{bmatrix}$.

### Solutions

1. Nothing: the rule needs $\det A \ne 0$.
2. $\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.

## Summary

- Each unknown is a ratio of areas or volumes.
