# 14.8 Cayley-Hamilton

**Question.** Can $A^{-1}$ be written with $A$ and $I$ only?

**You need:** 13.2, 14.2. **You get:** a matrix satisfies its own polynomial.

## The picture

For a $2\times2$ matrix, $I$, $A$ and $A^2$ lie in one plane of the space of matrices: they are dependent.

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
k = np.arange(0, 6)
plt.figure(figsize=(7, 4))
plt.semilogy(k, [np.linalg.matrix_power(A, int(m)).sum() for m in k], 'o-', color=BLUE, label='sum of the entries of A^k')
plt.xlabel('k'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $p(\lambda) = \det(\lambda I - A)$,

$$p(A) = 0 \tag{1}$$

Here $A^2 - 7A + 10I = 0$. Multiply by $A^{-1}$:

$$A^{-1} = \frac{7I - A}{10} \tag{2}$$

## Compute

```python
pA = A @ A - 7 * A + 10 * np.eye(2)
print('p(A) =\n' + showm(pA))
inv = 0.1 * (7 * np.eye(2) - A)
print('(7I - A)/10 =\n' + showm(inv))
```

```text
p(A) =
[ 0  0 ]
[ 0  0 ]
(7I - A)/10 =
[  0.3  -0.1 ]
[ -0.2   0.4 ]
```

## Check

```python
check(np.abs(pA).max() < 1e-12, 'p(A) = 0')
check(np.abs(inv - np.linalg.inv(A)).max() < 1e-12, 'inverse')
print('inverse from the polynomial')
```

```text
inverse from the polynomial
```

### Answer

Yes: $A^{-1} = (7I - A)/10$.

## Limits

It needs a non-zero determinant, and is no way to invert large matrices.

## Exercises

1. $A^2$ in terms of $A$ and $I$?
2. Is $p(\lambda)$ always the smallest polynomial that kills $A$?

### Solutions

1. $7A - 10I$.
2. No: $2I$ is killed by $\lambda - 2$.

## Summary

- $A^n$ and beyond are combinations of $I, \dots, A^{n-1}$.
