# 18.8 Functions of a matrix

**Question.** What is the square root of $\begin{bmatrix}5&4\\4&5\end{bmatrix}$?

**You need:** 18.5, 14.2. **You get:** $f(A)$ for any function $f$.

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
```

```python
def of_matrix(A, f):
    """f of a symmetric matrix, through its eigenvalues."""
    w, Q = np.linalg.eigh(A)
    return Q @ np.diag(f(w)) @ Q.T

A = np.array([[5, 4], [4, 5]])
R = of_matrix(A, np.sqrt)
t = np.linspace(0, 2 * np.pi, 200)
plt.figure(figsize=(6, 6))
for M, color, label in ((np.eye(2), GRAY, 'circle'), (R, BLUE, 'sqrt(A)'), (A, ORANGE, 'A')):
    image = M @ np.array([np.cos(t), np.sin(t)])
    plt.plot(image[0], image[1], color=color, linewidth=2, label=label)
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For normal $A = U\Lambda U^\dagger$:

$$f(A) = U f(\Lambda) U^\dagger = \sum_k f(\lambda_k) P_k \tag{1}$$

## Compute

```python
print('sqrt(A) =\n' + showm(R))
print('log(A) =\n' + showm(of_matrix(A, np.log)))
```

```text
sqrt(A) =
[ 2  1 ]
[ 1  2 ]
log(A) =
[ 1.0986  1.0986 ]
[ 1.0986  1.0986 ]
```

## Check

```python
from scipy.linalg import expm
check(np.abs(R @ R - A).max() < 1e-9, 'R R = A')
check(np.abs(R - np.array([[2, 1], [1, 2]])).max() < 1e-9, '2 1; 1 2')
check(np.abs(expm(of_matrix(A, np.log)) - A).max() < 1e-9, 'exp of log')
print('functions act on eigenvalues')
```

```text
functions act on eigenvalues
```

### Answer

$\begin{bmatrix}2&1\\1&2\end{bmatrix}$.

## Limits

There are three other symmetric square roots (other signs); this is the positive one. For non-normal matrices the definition needs more care.

## Exercises

1. $\log$ of a matrix with a zero eigenvalue?
2. $\cos^2A + \sin^2 A$?

### Solutions

1. Not defined.
2. $I$.

## Summary

- Apply $f$ to the eigenvalues, keep the eigenvectors.
