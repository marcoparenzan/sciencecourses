# 10.2 Orthogonal matrices: rigid movements

**Question.** Is $\begin{bmatrix}0.6&-0.8\\0.8&0.6\end{bmatrix}$ a rigid movement? Which one?

**You need:** 10.1, 2.4. **You get:** the matrices that keep lengths.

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
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
Q = np.array([[0.6, -0.8], [0.8, 0.6]])
plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(np.eye(2), extent=2); arrow((1, 0), BLUE); arrow((0, 1), ORANGE); plt.axis('equal'); plt.xlim(-3.5, 3.5); plt.ylim(-3.5, 3.5); plt.title('before')
plt.subplot(1, 2, 2); transformed_grid(Q, extent=2); arrow(Q[:, 0], BLUE); arrow(Q[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-3.5, 3.5); plt.ylim(-3.5, 3.5); plt.title('after Q')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$Q$ square with orthonormal columns is **orthogonal**:

$$Q^\mathsf{T}Q = I, \qquad Q^{-1} = Q^\mathsf{T} \tag{1}$$

Then $(Qx)\cdot(Qy) = x\cdot y$: lengths and angles are kept. $\det Q = +1$ (a rotation) or $-1$ (it includes a mirror).

## Compute

```python
angle = np.degrees(np.arctan2(Q[1, 0], Q[0, 0]))
print('Q^T Q =\n' + showm(Q.T @ Q))
print(f'det = {num(np.linalg.det(Q))}, angle = {num(angle, 2)} degrees')
```

```text
Q^T Q =
[ 1  0 ]
[ 0  1 ]
det = 1, angle = 53.13 degrees
```

## Check

```python
rng = np.random.default_rng(11)
for k in range(100):
    x, y = rng.standard_normal(2), rng.standard_normal(2)
    check(abs((Q @ x) @ (Q @ y) - x @ y) < 1e-10, 'dot products kept')
check(abs(np.linalg.det(Q) - 1) < 1e-12 and abs(angle - 53.13) < 0.01, 'a rotation by 53.13')
```

### Answer

Yes: a rotation by $53.13°$.

## Limits

A tall matrix with orthonormal columns has $Q^\mathsf{T}Q = I$ but $QQ^\mathsf{T} \neq I$: the latter is a projection.

## Exercises

1. Is a permutation matrix orthogonal?
2. Is a product of orthogonal matrices orthogonal?

### Solutions

1. Yes.
2. Yes: $(Q_1Q_2)^\mathsf{T}(Q_1Q_2) = I$.

## Summary

- Orthogonal: $Q^{-1} = Q^\mathsf{T}$.
- Rotations and reflections.
