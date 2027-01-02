# 18.10 The map of matrices

**Question.** Invertible, symmetric, orthogonal, normal, positive definite, projection, diagonalisable: which of these contains which?

**You need:** 10.2, 14.1, 16.5, 18.5. **You get:** one map of the square matrices and their factorisations.

## The picture

Among square matrices the families nest like this:

```text
square
├─ invertible                          (cuts across everything below)
└─ diagonalisable                      A = X Λ X⁻¹
   └─ normal   AᵀA = AAᵀ               A = U Λ U*   (U unitary, maybe complex)
      ├─ symmetric   A = Aᵀ            A = Q Λ Qᵀ   (Q real orthogonal)
      │  ├─ positive definite          all λ > 0
      │  ├─ projection  A² = A         λ is 0 or 1
      │  └─ real diagonal
      └─ orthogonal  AᵀA = I           all |λ| = 1
         └─ permutation
```

Two families are not branches of one another but **overlap**: a swap of two axes is symmetric and orthogonal. Only $I$ is at once positive definite and a projection.

And every matrix, square or not, has $A = CR$ (7.9) and $A = U\Sigma V^\mathsf{T}$ (17.2), with the pseudoinverse $V\Sigma^+U^\mathsf{T}$ (17.7). Square ones also have $PA = LU$ (5.7), $A = QR$ (10.4) and, over the complex numbers, the Jordan form (14.6).

## Equations

Eight $2\times2$ matrices, one for each region of the map, and seven properties. For a $2\times2$ matrix, diagonalisable over the complex numbers means

$$(a-d)^2 + 4bc \ne 0 \quad\text{(two different eigenvalues)}, \quad\text{or}\quad b = c = 0 \text{ and } a = d \tag{1}$$

and a symmetric matrix is positive definite when $a>0$ and $\det A>0$ (16.5).

## Compute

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
def space(radius=3, elevation=22, azimuth=-60, cell=(1, 1, 1)):
    """3-D axes: a box of half side radius, seen from this direction."""
    ax = plt.subplot(*cell, projection='3d')
    ax.set_xlim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_ylim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_zlim(-radius, radius)
    ax.view_init(elevation, azimuth)
    return ax
def arrow3(ax, v, color=BLUE, label=None, width=2):
    ax.quiver(0, 0, 0, v[0], v[1], v[2], color=color, label=label, linewidth=width)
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
matrices = [np.eye(2), np.zeros((2, 2)), np.array([[2, 1], [1, 2]]), np.array([[1, 0], [0, 0]]), np.array([[0, 1], [1, 0]]),
            np.array([[0, -1], [1, 0]]), np.array([[1, 1], [0, 2]]), np.array([[1, 1], [0, 1]])]
names = ['I', '0', '[2 1; 1 2]', '[1 0; 0 0]', '[0 1; 1 0]', '[0 -1; 1 0]', '[1 1; 0 2]', '[1 1; 0 1]']
props = ['inv', 'diag', 'normal', 'sym', 'orth', 'posdef', 'proj']

def family(A):
    det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
    disc = (A[0, 0] - A[1, 1]) ** 2 + 4 * A[0, 1] * A[1, 0]
    symmetric = np.array_equal(A, A.T)
    return [abs(det) > 1e-12,
            bool(disc != 0 or (A[0, 1] == 0 and A[1, 0] == 0)),
            np.array_equal(A.T @ A, A @ A.T),
            symmetric,
            np.array_equal(A.T @ A, np.eye(2)),
            bool(symmetric and A[0, 0] > 0 and det > 0),
            bool(symmetric and np.array_equal(A @ A, A))]

has = np.array([family(A) for A in matrices])
print(f"{'':12} " + ''.join(f'{p:7}' for p in props))
for name, row in zip(names, has):
    print(f'{name:12} ' + ''.join(f"{'yes' if v else '-':7}" for v in row))
```

```text
             inv    diag   normal sym    orth   posdef proj   
I            yes    yes    yes    yes    yes    yes    yes    
0            -      yes    yes    yes    -      -      yes    
[2 1; 1 2]   yes    yes    yes    yes    -      yes    -      
[1 0; 0 0]   -      yes    yes    yes    -      -      yes    
[0 1; 1 0]   yes    yes    yes    yes    yes    -      -      
[0 -1; 1 0]  yes    yes    yes    -      yes    -      -      
[1 1; 0 2]   yes    yes    -      -      -      -      -      
[1 1; 0 1]   yes    -      -      -      -      -      -      
```

The same table as a picture: a square where the matrix has the property. Rows are the matrices, columns the properties, in the order of the table.

```python
plt.figure(figsize=(8, 6))
for i in range(8):
    for j in range(7):
        if has[i, j]:
            plt.plot([j + 1], [8 - i], 's', color=BLUE, markersize=16)
    plt.text(-1.3, 8 - i, names[i])
for j, p in enumerate(props):
    plt.text(j + 0.7, 8.8, p)
plt.xlim(-1.5, 7.7); plt.ylim(0.3, 9.3)
plt.show()
```

![Figure 1](lesson.py_images/cell-005-1.png)

## Check

The arrows of the map, tested on the eight matrices: symmetric ⇒ normal ⇒ diagonalisable, orthogonal ⇒ normal and invertible, positive definite ⇒ symmetric and invertible. Then the trap: the quarter turn is normal, and no **real** $Q$ diagonalises it.

```python
for v in has:
    check(not v[3] or v[2], 'symmetric is normal')
    check(not v[2] or v[1], 'normal is diagonalisable')
    check(not v[4] or (v[2] and v[0]), 'orthogonal is normal and invertible')
    check(not v[5] or (v[3] and v[0]), 'positive definite is symmetric and invertible')
    check(not v[6] or v[3], 'an orthogonal projection is symmetric')
T = matrices[5]
d = (T[0, 0] - T[1, 1]) ** 2 + 4 * T[0, 1] * T[1, 0]
print(f'quarter turn: discriminant {num(d)}, eigenvalues +i and -i')
check(d < 0, 'no real eigenvalues')
```

```text
quarter turn: discriminant -4, eigenvalues +i and -i
```

### Answer

They nest: symmetric and orthogonal matrices are both normal, and normal matrices are diagonalisable by a **unitary** matrix. Invertibility is independent of that chain: the Jordan block is invertible and not diagonalisable, the zero matrix is diagonal and not invertible. A real orthogonal matrix is enough only for the **symmetric** ones: the quarter turn is normal, but its eigenvalues are $\pm i$, so it needs complex eigenvectors (13.5, 18.5).

## Limits

Eight examples cannot prove an inclusion, they can only disprove one; the proofs are in the lessons named. "Projection" means here the orthogonal projection (9.5): an oblique one satisfies $A^2=A$ without being symmetric. With rounded numbers every equality test needs a tolerance (20.2).

## Exercises

1. Give a matrix with $A^2=A$ that is not symmetric.
2. Which matrices are both orthogonal and positive definite?

### Solutions

1. $\begin{bmatrix}1&1\\0&0\end{bmatrix}$, an oblique projection.
2. Only $I$: all $|\lambda| = 1$ and all $\lambda > 0$.

## Summary

- Normal contains symmetric and orthogonal; diagonalisable contains normal.
- Real orthogonal diagonalisation is exactly for symmetric matrices.
