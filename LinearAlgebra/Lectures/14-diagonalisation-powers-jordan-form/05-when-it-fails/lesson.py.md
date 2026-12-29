# 14.5 When diagonalisation fails

**Question.** Why can $\begin{bmatrix}3&1\\0&3\end{bmatrix}$ not be diagonalised?

**You need:** 13.7, 14.1. **You get:** the obstruction, and what is near it.

## The picture

Make the eigenvalues slightly different, $3$ and $3+\varepsilon$: the two eigenvectors close up.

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
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
```

```python
plt.figure(figsize=(6, 4.5))
for e, color in ((2.0, BLUE), (0.7, ORANGE), (0.2, '#1b9e5a')):
    v = np.array([1.0, e])
    arrow(2 * v / np.linalg.norm(v), color, label=f'ε = {num(e)}')
arrow((2, 0), BLACK, label='first eigenvector')
plt.axis('equal'); plt.xlim(0, 2.5); plt.ylim(-0.2, 2.2); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

If $A = S\,3I\,S^{-1}$ then $A = 3I$. Our matrix is not $3I$, so no $S$ exists. It is $3I + N$ with

$$N = \begin{bmatrix}0&1\\0&0\end{bmatrix}, \qquad N^2 = 0 \tag{1}$$

## Compute

```python
def short(x):
    mantissa, exponent = f'{x:.0E}'.split('E')
    return f'{mantissa}E{int(exponent)}'

for e in (1e-1, 1e-4, 1e-7):
    S = np.column_stack([[1, 0], [1, e]])
    print(f'ε = {short(e)}: largest entry of S^-1 = {short(np.abs(np.linalg.inv(S)).max())}')
```

```text
ε = 1E-1: largest entry of S^-1 = 1E1
ε = 1E-4: largest entry of S^-1 = 1E4
ε = 1E-7: largest entry of S^-1 = 1E7
```

## Check

```python
A = np.array([[3, 1], [0, 3]])
N = A - 3 * np.eye(2)
check(np.all(N @ N == 0), 'N^2 = 0')
check(special_solutions(N).shape[1] == 1, 'one eigenvector only')
print('not diagonalisable')
```

```text
not diagonalisable
```

### Answer

Its only eigenvalue is 3 but it keeps one direction: there are not two independent eigenvectors.

## Limits

An arbitrarily small change makes it diagonalisable, but with a nearly singular $S$: the numbers become useless before the theory does.

## Exercises

1. $A^k$ using (1)?
2. Is $\begin{bmatrix}3&1\\0&4\end{bmatrix}$ diagonalisable?

### Solutions

1. $3^kI + k3^{k-1}N$.
2. Yes: distinct eigenvalues.

## Summary

- Defective matrices are limits of nearly parallel eigenvectors.
