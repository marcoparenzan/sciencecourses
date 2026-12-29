# 13.2 The characteristic polynomial

**Question.** What are the eigenvalues of $\begin{bmatrix}4&1\\2&3\end{bmatrix}$?

**You need:** 13.1, 11.2, 12.7. **You get:** eigenvalues as roots.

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
def cx(z, digits=4):
    """A complex number as a+bi, or a list of them, with at most this many decimals."""
    if np.ndim(z) > 0:
        return '[' + '  '.join(cx(v, digits) for v in np.asarray(z).flatten()) + ']'
    z = complex(z)
    re, im = num(z.real, digits), num(z.imag, digits)
    if im == '0':
        return re
    unit = 'i' if im == '1' else '-i' if im == '-1' else im + 'i'
    return unit if re == '0' else re + ('' if unit.startswith('-') else '+') + unit
```

```python
A = np.array([[4, 1], [2, 3]])
t = np.linspace(0, 7, 141)
plt.figure(figsize=(7, 4.5))
plt.plot(t, [np.linalg.det(A - l * np.eye(2)) for l in t], color=BLUE, linewidth=2, label='det(A - λI)')
plt.plot([0, 7], [0, 0], color=GRAY)
plt.plot([2, 5], [0, 0], 'o', color=BLACK, label='roots')
plt.xlabel('λ'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$p(\lambda) = \det(\lambda I - A)$ is a polynomial of degree $n$: its roots are the eigenvalues. For $2\times 2$

$$p(\lambda) = \lambda^2 - (a + d)\lambda + (ad - bc) \tag{1}$$

Here $\lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$.

## Compute

```python
p = np.real(np.poly(A))
print(f'coefficients {show(p, 4)}')
print(f'roots {cx(np.roots(p))}')
for l in (5.0, 2.0):
    print(f'lambda = {num(l)}: null space of A - λI\n' + showm(special_solutions(A - l * np.eye(2))))
```

```text
coefficients [1 -7 10]
roots [5  2]
lambda = 5: null space of A - λI
[ 1 ]
[ 1 ]
lambda = 2: null space of A - λI
[ -0.5 ]
[    1 ]
```

## Check

```python
check(abs(p[1] + 7) < 1e-12 and abs(p[2] - 10) < 1e-12, 'coefficients')
check(np.array_equal(A @ [1, 1], [5, 5]), '(1,1) with 5')
check(np.array_equal(A @ [-1, 2], [-2, 4]), '(-1,2) with 2')
print('5 and 2')
```

```text
5 and 2
```

### Answer

5 with eigenvector $(1,1)$, and 2 with eigenvector $(-1,2)$.

## Limits

For large matrices nobody expands the polynomial: its roots are too sensitive. Eigenvalues are computed by iterations on the matrix (20.7).

## Exercises

1. Eigenvalues of a triangular matrix?
2. When is 0 an eigenvalue?

### Solutions

1. The diagonal entries.
2. When $\det A = 0$.

## Summary

- Solve $\det(A - \lambda I) = 0$, then find each null space.
