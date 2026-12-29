# 8.3 Back and forth: B and its inverse

**Question.** Carla calls a point $(-4, 5)$. Get back Bruno's numbers without starting over.

**You need:** 3.6, 8.2. **You get:** how changes of basis invert and chain.

## The picture

| From | To | Matrix |
|---|---|---|
| Bruno | standard | $B$ |
| standard | Carla | $C^{-1}$ |
| Bruno | Carla | $C^{-1}B$ |
| Carla | Bruno | $B^{-1}C$ |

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
B = np.array([[2, -1], [1, 1]])
C = np.array([[1, 1], [0, 1]])
to_carla = np.linalg.inv(C) @ B
to_bruno = np.linalg.inv(B) @ C

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(to_carla, extent=3); arrow(to_carla[:, 0], BLUE); arrow(to_carla[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-6, 6); plt.ylim(-6, 6); plt.title('Bruno to Carla')
plt.subplot(1, 2, 2); transformed_grid(to_bruno, extent=3); arrow(to_bruno[:, 0], BLUE); arrow(to_bruno[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-6, 6); plt.ylim(-6, 6); plt.title('Carla to Bruno')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$P_{B\leftarrow C} = (P_{C\leftarrow B})^{-1} \tag{1}$$
$$P_{A\leftarrow C} = P_{A\leftarrow B}\,P_{B\leftarrow C} \tag{2}$$

The inner letters of (2) cancel, which shows the right order.

## Compute

```python
print('Bruno to Carla =\n' + showm(to_carla))
print('Carla to Bruno =\n' + showm(to_bruno))
bruno = to_bruno @ [-4, 5]
print('Bruno: ' + show(bruno, 4))
```

```text
Bruno to Carla =
[ 1  -2 ]
[ 1   1 ]
Carla to Bruno =
[  0.3333  0.6667 ]
[ -0.3333  0.3333 ]
Bruno: [2 3]
```

## Check

```python
product = to_bruno @ to_carla
print(showm(product))
check(np.linalg.norm(bruno - [2, 3]) < 1e-12, '(2, 3)')
check(np.abs(product - np.eye(2)).max() < 1e-12, 'inverses')
```

```text
[ 1  0 ]
[ 0  1 ]
```

### Answer

Bruno's numbers are $(2, 3)$ again.

## Limits

Each inversion costs digits when a basis is nearly dependent. Orthonormal bases are the safe case: their inverse is the transpose (10.2).

## Exercises

1. Write $P_{E\leftarrow C}$ and $P_{C\leftarrow E}$.
2. Is (2) true when $A = C$?

### Solutions

1. $C$ and $C^{-1}$.
2. Yes: it gives $I$.

## Summary

- The way back is the inverse.
- Translations chain like products, letters cancelling.
