# 15.5 The exponential of a matrix

**Question.** What is $e^{\theta J}$ for the quarter turn $J$?

**You need:** 15.2, 12.1. **You get:** $e^A$.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
from scipy.linalg import expm
J = np.array([[0, -1], [1, 0]])
plt.figure(figsize=(6, 6))
circle()
for th, color in ((0.0, GRAY), (0.5, BLUE), (1.0, ORANGE), (1.5, '#1b9e5a')):
    arrow(expm(th * J)[:, 0], color, label=f'θ = {num(th)}')
plt.axis('equal'); plt.xlim(-0.3, 1.4); plt.ylim(-0.3, 1.4); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$e^A = \sum_{k=0}^\infty \frac{A^k}{k!} \tag{1}$$

If $A = S\Lambda S^{-1}$ then $e^A = S e^\Lambda S^{-1}$. Since $J^2 = -I$, the series of $\theta J$ splits into cosine and sine:

$$e^{\theta J} = \cos\theta\, I + \sin\theta\, J \tag{2}$$

## Compute

```python
t = 1
print('e^J =\n' + showm(expm(J)))
total, term = np.eye(2), np.eye(2)
for k in range(1, 21):
    term = (1.0 / k) * (term @ J)
    total = total + term
print('20 terms of the series =\n' + showm(total))
```

```text
e^J =
[ 0.5403  -0.8415 ]
[ 0.8415   0.5403 ]
20 terms of the series =
[ 0.5403  -0.8415 ]
[ 0.8415   0.5403 ]
```

## Check

```python
R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
check(np.abs(expm(J) - R).max() < 1e-12, 'rotation')
check(np.abs(total - R).max() < 1e-12, 'series')
print('the rotation by theta')
```

```text
the rotation by theta
```

### Answer

The rotation by $\theta$ radians.

## Limits

$e^A$ is **not** the matrix of the exponentials of the entries.

## Exercises

1. $e^0$ for the zero matrix?
2. $\det e^A$?

### Solutions

1. $I$.
2. $e^{\operatorname{tr}A}$, never zero.

## Summary

- The exponential of a generator of turns is a turn.
