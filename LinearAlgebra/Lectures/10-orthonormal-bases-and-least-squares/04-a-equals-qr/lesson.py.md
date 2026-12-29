# 10.4 A = QR

**Question.** What matrix connects the vectors of 10.3 before and after?

**You need:** 10.3, 5.6. **You get:** the second great factorisation.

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
def rref(A):
    """The reduced row echelon form of A and the numbers of its pivot columns."""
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
    R[np.abs(R) < 1e-12] = 0
    return R, pivots
def gram_basis(A):
    """An orthonormal basis of the column space: Gram-Schmidt, applied twice, on the pivot columns."""
    A = np.array(A, dtype=float)
    basis = []
    for j in rref(A)[1]:
        v = A[:, j]
        for again in range(2):
            for q in basis:
                v = v - (q @ v) * q
        basis.append(v / np.linalg.norm(v))
    return np.column_stack(basis)
```

```python
A = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
Q = gram_basis(A)
R = Q.T @ A
plt.figure(figsize=(12, 3.8))
for k, M, title in ((1, A, 'A'), (2, Q, 'Q: orthonormal'), (3, R, 'R: triangular')):
    plt.subplot(1, 3, k)
    plt.imshow(M, extent=(0, 3, 0, 3), vmin=-2, vmax=2, interpolation='nearest', aspect='auto')
    for i in range(3):
        for j in range(3):
            plt.text(j + 0.2, 2.45 - i, '0' if abs(M[i, j]) < 1e-12 else num(M[i, j], 2))
    plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The $k$-th input uses only the first $k$ of the $q$'s:

$$A = QR, \qquad R = Q^\mathsf{T}A \ \text{upper triangular} \tag{1}$$

with $r_{ij} = q_i \cdot a_j$. Then the normal equations become easy:

$$R\hat x = Q^\mathsf{T}b \tag{2}$$

## Compute

```python
clean = np.where(np.abs(R) < 1e-12, 0, R)
print('Q =\n' + showm(Q) + '\nR =\n' + showm(clean))
```

```text
Q =
[ 0.7071   0.4082  -0.5774 ]
[ 0.7071  -0.4082   0.5774 ]
[      0   0.8165   0.5774 ]
R =
[ 1.4142  0.7071  0.7071 ]
[      0  1.2247  0.4082 ]
[      0       0  1.1547 ]
```

## Check

```python
check(np.abs(Q @ R - A).max() < 1e-12, 'Q R = A')
check(abs(R[1, 0]) < 1e-12 and abs(R[2, 0]) < 1e-12 and abs(R[2, 1]) < 1e-12, 'triangular')
print(f'r11 = {num(R[0, 0])}, r22 = {num(R[1, 1])}, r33 = {num(R[2, 2])}')
```

```text
r11 = 1.4142, r22 = 1.2247, r33 = 1.1547
```

### Answer

The upper triangular $R = Q^\mathsf{T}A$: $A = QR$.

## Limits

Some libraries return $R$ with negative diagonal entries and the matching columns of $Q$ reversed: both are valid.

## Exercises

1. What is $\lvert\det A\rvert$ in terms of $R$?
2. Why does (2) follow?

### Solutions

1. The product of the absolute diagonal entries.
2. $A^\mathsf{T}A = R^\mathsf{T}R$.

## Summary

- Gram-Schmidt is the factorisation $A = QR$.
