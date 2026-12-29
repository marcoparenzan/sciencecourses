# 8.2 The change of basis matrix, and which way it goes

**Question.** Bruno uses $b_1 = (2,1)$, $b_2 = (-1,1)$. Carla uses $c_1 = (1,0)$, $c_2 = (1,1)$. Bruno calls a point $(2, 3)$. What does Carla call it?

**You need:** 8.1. **You get:** one matrix that translates from one basis to another.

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
v = B @ [2, 3]

plt.figure(figsize=(9, 4.6))
plt.subplot(1, 2, 1); transformed_grid(B, extent=5, color='#d0d0d0'); arrow(B[:, 0], BLUE); arrow(B[:, 1], ORANGE); arrow(v, BLACK); plt.axis('equal'); plt.xlim(-5, 5); plt.ylim(-1, 7); plt.title("Bruno's grid")
plt.subplot(1, 2, 2); transformed_grid(C, extent=7, color='#d0d0d0'); arrow(C[:, 0], BLUE); arrow(C[:, 1], ORANGE); arrow(v, BLACK); plt.axis('equal'); plt.xlim(-5, 5); plt.ylim(-1, 7); plt.title("Carla's grid")
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

One arrow, two grids.

## Equations

Both describe the same arrow:

$$v = B\,[v]_B = C\,[v]_C \tag{1}$$

so

$$[v]_C = \underbrace{C^{-1}B}_{P_{C \leftarrow B}}\,[v]_B \tag{2}$$

Read $P_{C\leftarrow B}$ from right to left: it takes Bruno's numbers and gives Carla's. **Its columns are Bruno's basis arrows written in Carla's coordinates.**

## Compute

```python
P = np.linalg.inv(C) @ B
print('P =\n' + showm(P))
carla = P @ [2, 3]
print('Carla: ' + show(carla, 4))
```

```text
P =
[ 1  -2 ]
[ 1   1 ]
Carla: [-4 5]
```

## Check

```python
print("Bruno's arrow: " + show(v, 2) + ", Carla's arrow: " + show(C @ carla, 2))
for j in range(2):
    print(f'b{j + 1} for Carla: {show(np.linalg.solve(C, B[:, j]), 2)}')
check(np.linalg.norm(carla - [-4, 5]) < 1e-12, '(-4, 5)')
check(np.linalg.norm(C @ carla - v) < 1e-12, 'same arrow')
```

```text
Bruno's arrow: [1 5], Carla's arrow: [1 5]
b1 for Carla: [1 1]
b2 for Carla: [-2 1]
```

### Answer

Carla calls it $(-4, 5)$.

## Limits

The commonest mistake is using $P$ the wrong way round. Test on a basis arrow: $[b_1]_B = (1,0)$ must give $b_1$ in the new coordinates.

## Exercises

1. What is $P_{E \leftarrow B}$, where $E$ is the standard basis?
2. What is $P_{B\leftarrow B}$?

### Solutions

1. $B$.
2. $I$.

## Summary

- $P_{C \leftarrow B} = C^{-1}B$.
- Its columns are the old basis in new coordinates.
