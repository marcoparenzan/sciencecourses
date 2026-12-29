# 6.8 Spaces whose vectors are matrices

**Question.** Can every square matrix be split into a symmetric part and an antisymmetric one?

**You need:** 3.8, 6.6. **You get:** matrices as points of a space of their own.

## The picture

A symmetric movement stretches along perpendicular axes; an antisymmetric one turns by a right angle and stretches:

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
A = np.array([[1, 2], [4, 3]])
S = np.array([[1, 3], [3, 3]])
K = np.array([[0, -1], [1, 0]])
plt.figure(figsize=(12, 4))
for i, M, title in ((1, A, 'A'), (2, S, 'symmetric part'), (3, K, 'antisymmetric part')):
    plt.subplot(1, 3, i); transformed_grid(M, extent=1); arrow(M[:, 0], BLUE); arrow(M[:, 1], ORANGE)
    plt.axis('equal'); plt.xlim(-8, 8); plt.ylim(-8, 8); plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A = \underbrace{\tfrac12(A + A^\mathsf{T})}_{S,\;S^\mathsf{T} = S} + \underbrace{\tfrac12(A - A^\mathsf{T})}_{K,\;K^\mathsf{T} = -K} \tag{1}$$

The $n\times n$ matrices form a space of dimension $n^2$. Symmetric ones are a subspace of dimension $n(n+1)/2$, antisymmetric ones of dimension $n(n-1)/2$.

## Compute

```python
sym = (A + A.T) / 2
anti = (A - A.T) / 2
print(showm(sym) + '\n+\n' + showm(anti))
for n in (2, 3, 10):
    print(f'n = {n}: {n * n} = {n * (n + 1) // 2} + {n * (n - 1) // 2}')
```

```text
[ 1  3 ]
[ 3  3 ]
+
[ 0  -1 ]
[ 1   0 ]
n = 2: 4 = 3 + 1
n = 3: 9 = 6 + 3
n = 10: 100 = 55 + 45
```

## Check

```python
check(np.array_equal(sym, S) and np.array_equal(anti, K), 'the two parts')
check(np.array_equal(sym + anti, A), 'they add up to A')
print('split')
```

```text
split
```

### Answer

Yes, in exactly one way, by (1).

## Limits

The product of two symmetric matrices is usually not symmetric: the subspace is closed under sums, not under multiplication.

## Exercises

1. What is on the diagonal of an antisymmetric matrix?
2. Dimension of the diagonal 3×3 matrices?

### Solutions

1. Zeros.
2. 3.

## Summary

- Matrices can be added and scaled: they are vectors.
- Symmetric and antisymmetric matrices are complementary subspaces.
