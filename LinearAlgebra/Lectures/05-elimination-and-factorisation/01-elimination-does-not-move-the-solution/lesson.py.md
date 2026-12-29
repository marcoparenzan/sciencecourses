# 5.1 Elimination does not move the solution

**Question.** We replace the equation $x + y = 5$ by itself minus half of $2x - y = 1$. The line changes. Does the solution?

**You need:** 4.1. **You get:** why elimination is allowed.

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
t = np.linspace(-1, 5)

plt.figure()
plt.plot(t, 2 * t - 1, color=BLUE, linewidth=2.5, label='2x - y = 1')
for k in (0.0, -0.2, -0.35):
    plt.plot(t, (5 + k * 1 - (1 + k * 2) * t) / (1 - k), color='#cccccc', linewidth=1)
plt.plot(t, 5 - t, color=ORANGE, linewidth=1.5, label='x + y = 5')
plt.plot(t, np.full(len(t), 3.0), color='#1b9e5a', linewidth=2.5, label='1.5 y = 4.5')
plt.plot([2], [3], 'o', color=BLACK, markersize=9)
plt.grid(True); plt.xlim(-1, 5); plt.ylim(-1, 7); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Adding a multiple of the blue equation to the orange one swings the orange line **around the common point**. When the $x$ has gone, the line is horizontal and shows $y$ at once.

## Equations

If $(x, y)$ satisfies both $E_1$ and $E_2$, it satisfies $E_2 + k E_1$. And we can go back, by subtracting $k E_1$. So

$$\{E_1, E_2\} \quad\text{and}\quad \{E_1,\; E_2 + kE_1\} \tag{1}$$

have **the same solutions**. With $k = -\tfrac12$:

$$\tfrac32\, y = \tfrac92 \tag{2}$$

## Compute

```python
e1, e2 = np.array([2, -1, 1]), np.array([1, 1, 5])
k = -e2[0] / e1[0]
e3 = e2 + k * e1
print(f'k = {num(k)}, new equation: {show(e3, 2)}')
y = e3[2] / e3[1]
x = (e1[2] - e1[1] * y) / e1[0]
print(f'y = {num(y)}, x = {num(x)}')
```

```text
k = -0.5, new equation: [0 1.5 4.5]
y = 3, x = 2
```

## Check

```python
check(x == 2 and y == 3, '(2, 3)')
again = e3 - k * e1
print('back again: ' + show(again, 2))
check(np.array_equal(again, e2), 'the step is reversible')
```

```text
back again: [1 1 5]
```

### Answer

No: the solution stays $(2, 3)$.

## Limits

Multiplying an equation by zero is not reversible and can add solutions. Every step of elimination must be one that can be undone.

## Exercises

1. Name the three reversible steps.
2. Does the column picture stay the same too?

### Solutions

1. Add a multiple of one equation to another, exchange two, multiply one by a non-zero number.
2. No: the columns and $b$ change. Their weights do not.

## Summary

- Elimination replaces equations by equivalent ones.
- Geometrically, lines and planes swing around the solution.
