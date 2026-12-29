# 14.2 Powers of a matrix

**Question.** What is $\begin{bmatrix}4&1\\2&3\end{bmatrix}^{10}$, without nine multiplications?

**You need:** 14.1. **You get:** powers through eigenvalues.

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
A = np.array([[4, 1], [2, 3]])
k = np.arange(1, 11)
plt.figure(figsize=(7, 4.5))
plt.semilogy(k, [np.linalg.matrix_power(A, int(m))[0, 0] for m in k], color=BLUE, linewidth=2, label='entry of A^k')
plt.semilogy(k, [5.0 ** int(m) for m in k], '--', color=GRAY, label='5^k')
plt.xlabel('k'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The inner factors cancel:

$$A^k = S\Lambda^k S^{-1} \tag{1}$$

Only the eigenvalues are raised to the power. The largest soon dominates.

## Compute

```python
S = np.array([[1, -1], [1, 2]])
L = np.diag([5.0 ** 10, 2.0 ** 10])
via_eigen = S @ L @ np.linalg.inv(S)
print('S L^10 S^-1 =\n' + showm(via_eigen, 0))
print('A^10 =\n' + showm(np.linalg.matrix_power(A, 10), 0))
```

```text
S L^10 S^-1 =
[ 6510758  3254867 ]
[ 6509734  3255891 ]
A^10 =
[ 6510758  3254867 ]
[ 6509734  3255891 ]
```

## Check

```python
check(np.abs(via_eigen - np.linalg.matrix_power(A, 10)).max() < 1e-6, 'same matrix')
check(np.linalg.matrix_power(A, 10)[0, 0] == 6510758, 'first entry')
print('powers from eigenvalues')
```

```text
powers from eigenvalues
```

### Answer

The entry top left is 6510758; the whole matrix is $S\,\mathrm{diag}(5^{10}, 2^{10})\,S^{-1}$.

## Limits

For exact integers, repeated squaring is safer than floating eigenvalues.

## Exercises

1. $A^{-1}$ from (1)?
2. A square root of $A$?

### Solutions

1. $S\Lambda^{-1}S^{-1}$.
2. $S\sqrt{\Lambda}S^{-1}$.

## Summary

- Powers, inverses and roots act on the eigenvalues.
