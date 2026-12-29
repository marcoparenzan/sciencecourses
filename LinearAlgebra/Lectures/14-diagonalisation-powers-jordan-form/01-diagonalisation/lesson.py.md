# 14.1 A = SΛS⁻¹: change to the eigenvector basis

**Question.** In which basis is $\begin{bmatrix}4&1\\2&3\end{bmatrix}$ just a stretch?

**You need:** 13.2, 8.6. **You get:** diagonalisation.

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
A, S = np.array([[4, 1], [2, 3]]), np.array([[1, -1], [1, 2]])
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1); transformed_grid(S, 3, GRAY); transformed_grid(A @ S, 1, BLUE); plt.axis('equal'); plt.xlim(-8, 8); plt.ylim(-8, 8); plt.title('standard basis view')
plt.subplot(1, 2, 2); transformed_grid(np.eye(2), 3, GRAY); transformed_grid([[5, 0], [0, 2]], 1, BLUE); plt.axis('equal'); plt.xlim(-8, 8); plt.ylim(-8, 8); plt.title('eigenvector coordinates')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Put independent eigenvectors in the columns of $S$. Then $AS = S\Lambda$, so

$$A = S\Lambda S^{-1}, \qquad \Lambda = \mathrm{diag}(\lambda_1, \dots, \lambda_n) \tag{1}$$

Read right to left: find the eigen-coordinates, stretch each, come back.

## Compute

```python
L = np.linalg.inv(S) @ A @ S
print('S^-1 A S =\n' + showm(L))
```

```text
S^-1 A S =
[ 5  0 ]
[ 0  2 ]
```

## Check

```python
check(np.abs(L - np.diag([5, 2])).max() < 1e-12, 'diagonal')
print('diagonal in the eigenvector basis')
```

```text
diagonal in the eigenvector basis
```

### Answer

In the basis $(1,1)$, $(-1,2)$: stretches by 5 and 2.

## Limits

It needs $n$ independent eigenvectors. Distinct eigenvalues guarantee them; repeated ones may not.

## Exercises

1. Is $S$ unique?
2. $\det A$ from (1)?

### Solutions

1. No: columns can be rescaled or reordered (with $\Lambda$).
2. $\prod \lambda_k$.

## Summary

- Diagonal means: the right basis.
