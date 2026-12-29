# 6.7 Spaces whose vectors are polynomials and functions

**Question.** Can taking a derivative be written as a matrix?

**You need:** 6.5, 2.1. **You get:** linear maps on functions.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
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
x = np.linspace(-1.5, 1.5, 200)
plt.figure()
plt.plot(x, 1 + 2 * x + 3 * x**2 + 4 * x**3, color=BLUE, linewidth=2, label='p')
plt.plot(x, 2 + 6 * x + 12 * x**2, color=ORANGE, linewidth=2, label="p'")
plt.grid(True); plt.xlim(-1.5, 1.5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Polynomials of degree at most 3 add and scale: a space of dimension 4 with basis $1, x, x^2, x^3$. The derivative is linear:

$$(ap + bq)' = a p' + b q' \tag{1}$$

So it has a matrix, whose columns are the derivatives of the basis: $0, 1, 2x, 3x^2$.

$$D = \begin{bmatrix}0&1&0&0\\0&0&2&0\\0&0&0&3\\0&0&0&0\end{bmatrix} \tag{2}$$

## Compute

```python
D = np.array([[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]])
p = np.array([1, 2, 3, 4])
dp = D @ p
print("p' = " + show(dp, 0))
print('null space (constants):\n' + showm(special_solutions(D)))
print(f'rank {np.linalg.matrix_rank(D)}')
```

```text
p' = [2 6 12 0]
null space (constants):
[ 1 ]
[ 0 ]
[ 0 ]
[ 0 ]
rank 3
```

## Check

Against a numerical slope, and the fourth derivative:

```python
def P(t):
    return p[0] + p[1] * t + p[2] * t**2 + p[3] * t**3

slope = (P(0.7 + 1e-6) - P(0.7 - 1e-6)) / 2e-6
exact = dp[0] + dp[1] * 0.7 + dp[2] * 0.49
print(f'slope {num(slope)}, from D {num(exact)}')
D4 = D @ D @ D @ D
check(abs(slope - exact) < 1e-5 and np.all(D4 == 0), 'D^4 = 0')
```

```text
slope 12.08, from D 12.08
```

### Answer

Yes. On cubics it is the matrix (2); it flattens the constants and has rank 3.

## Limits

On all functions the derivative is still linear but no finite matrix holds it. On a grid it becomes a large sparse one (24.8).

## Exercises

1. Why is $D^4 = 0$?
2. Is integration from 0 a map from cubics to cubics?

### Solutions

1. The fourth derivative of a cubic vanishes.
2. No: it can reach degree 4.

## Summary

- Functions can be vectors.
- A linear operation on them becomes a matrix once a basis is chosen.
