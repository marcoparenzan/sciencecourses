# 16.5 Positive definite: five tests

**Question.** Is $\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{bmatrix}$ positive definite?

**You need:** 16.3, 5.3, 11.4. **You get:** equivalent tests.

## The picture

The set $x^\mathsf{T}Ax = 1$ is an ellipsoid when $A$ is positive definite. Its axes:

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
def eig_sorted(A):
    """Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive."""
    w, v = np.linalg.eig(np.array(A))
    w, v = np.array(w, dtype=complex), np.array(v, dtype=complex)
    order = sorted(range(len(w)), key=lambda k: (-round(w[k].real, 9), -w[k].imag))
    w, v = w[order], v[:, order]
    for j in range(v.shape[1]):
        size = np.abs(v[:, j])
        lead = v[int(np.argmax(size >= size.max() - 1e-9)), j]
        v[:, j] = v[:, j] * (lead.conjugate() / abs(lead))
    return w, v
```

```python
A = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
w, Q = eig_sorted(A)
w, Q = w.real, Q.real
plt.figure(figsize=(7, 6))
ax = space(1.1, 35, -15)
for k, color in enumerate([BLUE, ORANGE, '#1b9e5a']):
    arrow3(ax, Q[:, k] / np.sqrt(w[k]), color, label=f'λ = {num(w[k], 3)}')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For symmetric $A$ these are equivalent:

1. $x^\mathsf{T}Ax > 0$ for every $x \ne 0$
2. every eigenvalue is positive
3. every pivot is positive
4. every leading determinant is positive
5. $A = R^\mathsf{T}R$ with independent columns in $R$

## Compute

```python
minors = np.array([np.linalg.det(A[:n, :n]) for n in (1, 2, 3)])
pivots = np.array([minors[0], minors[1] / minors[0], minors[2] / minors[1]])
print(f'eigenvalues        {show(w, 4)}')
print(f'leading determinants {show(minors, 4)}')
print(f'pivots             {show(pivots, 4)}')
L = np.linalg.cholesky(A)
print('L with A = L L^T =\n' + showm(L))
```

```text
eigenvalues        [3.4142 2 0.5858]
leading determinants [2 3 4]
pivots             [2 1.5 1.3333]
L with A = L L^T =
[  1.4142        0       0 ]
[ -0.7071   1.2247       0 ]
[       0  -0.8165  1.1547 ]
```

## Check

```python
check(np.all(w > 0) and np.all(minors > 0) and np.all(pivots > 0), 'all positive')
check(np.abs(L @ L.T - A).max() < 1e-12, 'factor')
rng = np.random.default_rng(3)
for k in range(200):
    x = rng.standard_normal(3)
    check(x @ A @ x > 0, 'positive form')
print('positive definite')
```

```text
positive definite
```

### Answer

Yes: eigenvalues $2-\sqrt2$, 2, $2+\sqrt2$ and pivots $2, 3/2, 4/3$ are all positive.

## Limits

Checking many random $x$ proves nothing; the other tests do.

## Exercises

1. Is $I$ positive definite?
2. Positive entries: is that enough?

### Solutions

1. Yes.
2. No: $\begin{bmatrix}1&2\\2&1\end{bmatrix}$ has eigenvalue $-1$.

## Summary

- Positive definite: every direction curves upwards.
