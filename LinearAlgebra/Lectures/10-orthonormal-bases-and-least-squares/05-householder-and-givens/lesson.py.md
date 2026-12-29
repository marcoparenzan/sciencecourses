# 10.5 Householder reflections and Givens rotations

**Question.** Gram-Schmidt is exact on paper. Why do libraries not use it as written?

**You need:** 9.6, 10.4. **You get:** QR by rigid movements, and a failure to remember.

## The picture

A Givens rotation turns a column until one component vanishes:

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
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
def sci(x):
    """A number as 1.23E-4, with at most two decimals."""
    mantissa, exponent = f'{x:.2E}'.split('E')
    return f"{mantissa.rstrip('0').rstrip('.')}E{int(exponent):+d}"
```

```python
v = np.array([3, 4])
r = np.linalg.norm(v)
G = np.array([[v[0] / r, v[1] / r], [-v[1] / r, v[0] / r]])
plt.figure()
arrow(v, BLUE, label='v'); arrow(G @ v, ORANGE, label='G v')
t = np.linspace(0, np.pi / 2, 60)
plt.plot(5 * np.cos(t), 5 * np.sin(t), '--', color=GRAY, linewidth=1)
plt.grid(True); plt.axis('equal'); plt.xlim(-1, 6); plt.ylim(-1, 5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Givens:** a rotation in one coordinate plane zeroes one entry. **Householder:** a mirror (9.6) zeroes a whole column below the diagonal. Both are orthogonal, so errors are not magnified.

$$G = \frac1r\begin{bmatrix}a&b\\-b&a\end{bmatrix},\quad r=\sqrt{a^2+b^2}, \qquad G\begin{bmatrix}a\\b\end{bmatrix}=\begin{bmatrix}r\\0\end{bmatrix} \tag{1}$$

## Compute

Nearly parallel columns break plain Gram-Schmidt:

```python
eps = 1e-8
columns = [np.array(column) for column in ([1, eps, 0, 0], [1, 0, eps, 0], [1, 0, 0, eps])]
q = []
for a in columns:
    w = a
    for u in q:
        w = w - (u @ a) * u
    q.append(w / np.linalg.norm(w))
print(f'classical Gram-Schmidt: q2.q3 = {num(q[1] @ q[2])}')
safe = gram_basis(np.column_stack(columns))
print(f'Orth, two passes:       q2.q3 = {sci(safe[:, 1] @ safe[:, 2])}')
```

```text
classical Gram-Schmidt: q2.q3 = 0.5
Orth, two passes:       q2.q3 = 0E+0
```

## Check

```python
print('G v = ' + show(G @ v, 4))
check(np.linalg.norm(G @ v - [5, 0]) < 1e-12, '(5, 0)')
check(abs(q[1] @ q[2] - 0.5) < 1e-6 and abs(safe[:, 1] @ safe[:, 2]) < 1e-12, 'lost and kept')
```

```text
G v = [5 0]
```

### Answer

In floating point it can lose orthogonality completely: here two "orthogonal" vectors make an angle of $60°$.

## Limits

Gram-Schmidt done in modified form, or twice, is good enough for many uses. Householder is the standard for dense matrices.

## Exercises

1. How many Givens rotations make a 3×3 matrix triangular?
2. Why are orthogonal steps safe?

### Solutions

1. Three.
2. They do not change lengths, so errors do not grow.

## Summary

- QR in practice: mirrors or rotations.
- Exact algebra and floating point are not the same.
