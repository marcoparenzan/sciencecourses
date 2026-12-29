# 12.1 A number that turns by a quarter

**Question.** Which movement of the plane, done twice, turns every arrow to its opposite?

**You need:** 2.3, 3.1. **You get:** the number $i$ as a movement.

## The picture

Multiplying by $-1$ turns an arrow by half a turn. Half of that movement is a quarter turn.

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
def cx(z, digits=4):
    """A complex number as a+bi, or a list of them, with at most this many decimals."""
    if np.ndim(z) > 0:
        return '[' + '  '.join(cx(v, digits) for v in np.asarray(z).flatten()) + ']'
    z = complex(z)
    re, im = num(z.real, digits), num(z.imag, digits)
    if im == '0':
        return re
    unit = 'i' if im == '1' else '-i' if im == '-1' else im + 'i'
    return unit if re == '0' else re + ('' if unit.startswith('-') else '+') + unit
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
J = np.array([[0, -1], [1, 0]])
v = np.array([2, 1])
once = J @ v
twice = J @ once
plt.figure(figsize=(6, 6))
arrow(v, BLUE, label='v'); arrow(once, ORANGE, label='J v'); arrow(twice, '#1b9e5a', label='J J v')
circle(np.linalg.norm(v))
plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.grid(True); plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The quarter turn counterclockwise is

$$J = \begin{bmatrix}0&-1\\1&0\end{bmatrix}, \qquad J^2 = -I \tag{1}$$

No real number $x$ has $x^2 = -1$. A *movement* does. We give it a name, $i$, with

$$i^2 = -1 \tag{2}$$

and we allow the numbers $a + bi$: stretch by $a$, plus a stretch by $b$ of the quarter turn.

## Compute

```python
print('J J =\n' + showm(J @ J))
print(f'i * i = {cx(1j * 1j)}')
print(f'i * (2+i) = {cx(1j * (2 + 1j))}')
```

```text
J J =
[ -1   0 ]
[  0  -1 ]
i * i = -1
i * (2+i) = -1+2i
```

## Check

```python
check(np.array_equal(J @ J, [[-1, 0], [0, -1]]), 'J^2 = -I')
check(abs(1j * (2 + 1j) - complex(once[0], once[1])) < 1e-12, 'i times is J times')
print('multiplying by i is the quarter turn')
```

```text
multiplying by i is the quarter turn
```

### Answer

The quarter turn: $J^2 = -I$. The clockwise quarter turn does it too.

## Limits

$i$ is not on the number line, so $a + bi < c + di$ has no meaning.

## Exercises

1. What is $i^3$?
2. Which number is the clockwise quarter turn?

### Solutions

1. $-i$.
2. $-i$.

## Summary

- $i$ is the quarter turn; $i^2 = -1$ is two quarter turns.
- $a + bi$ is a movement: stretch, plus stretched quarter turn.
