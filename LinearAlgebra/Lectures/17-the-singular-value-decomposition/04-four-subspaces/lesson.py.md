# 17.4 The four subspaces again, with orthonormal bases

**Question.** Give orthonormal bases of the four subspaces of $\begin{bmatrix}1&2\\2&4\\3&6\end{bmatrix}$.

**You need:** 7.6, 17.3. **You get:** all four at once.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
def svd_signed(A):
    """Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive."""
    U, S, Vt = np.linalg.svd(np.array(A, dtype=float), full_matrices=False)
    for j in range(len(S)):
        size = np.abs(U[:, j])
        if U[int(np.argmax(size >= size.max() - 1e-9)), j] < 0:
            U[:, j], Vt[j] = -U[:, j], -Vt[j]
    return U, S, Vt
```

```python
A = np.array([[1, 2], [2, 4], [3, 6]])
U, S, Vt = svd_signed(A)
plt.figure(figsize=(6, 6))
v1, v2 = Vt[0], Vt[1]
arrow(v1, BLUE, label='row space'); arrow(v2, ORANGE, label='null space')
circle()
plt.axis('equal'); plt.xlim(-1.4, 1.4); plt.ylim(-1.4, 1.4); plt.legend(loc='lower right'); plt.title('the input plane')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $r$ non-zero singular values:

| Space | Basis |
|---|---|
| row space | $v_1, \dots, v_r$ |
| null space | $v_{r+1}, \dots, v_n$ |
| column space | $u_1, \dots, u_r$ |
| left null space | $u_{r+1}, \dots, u_m$ |

## Compute

```python
rank = int(np.sum(S > 1e-9))
u1 = U[:, 0]
print(f'singular values {show(S)}, rank {rank}')
print(f'row space {show(v1)}, null space {show(v2)}')
print(f'column space {show(u1)}')
print('left null space:\n' + showm(gram_basis(special_solutions(A.T))))
```

```text
singular values [8.3666 0.0000], rank 1
row space [0.4472 0.8944], null space [0.8944 -0.4472]
column space [0.2673 0.5345 0.8018]
left null space:
[ -0.8944  -0.3586 ]
[  0.4472  -0.7171 ]
[       0   0.5976 ]
```

## Check

```python
check(rank == 1 and abs(S[0] - np.sqrt(70)) < 1e-9, 'rank 1, sqrt 70')
check(np.linalg.norm(A @ v2) < 1e-9, 'null space')
left = gram_basis(special_solutions(A.T))
check(abs(u1 @ left[:, 0]) < 1e-9 and abs(u1 @ left[:, 1]) < 1e-9, 'perpendicular to the column space')
print('four subspaces')
```

```text
four subspaces
```

### Answer

Row space $(1,2)/\sqrt5$, null space $(2,-1)/\sqrt5$, column space $(1,2,3)/\sqrt{14}$, and two unit vectors at right angles to it.

## Limits

Numerical rank depends on where "zero" is drawn.

## Exercises

1. Why $\sigma_1 = \sqrt{70}$?
2. Dimension of the left null space of a $5\times3$ of rank 2?

### Solutions

1. $|(1,2,3)|\cdot|(1,2)| = \sqrt{14}\sqrt5$.
2. 3.

## Summary

- The SVD hands out orthonormal bases for all four subspaces.
