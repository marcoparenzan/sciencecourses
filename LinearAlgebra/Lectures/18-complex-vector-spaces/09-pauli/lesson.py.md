# 18.9 The Pauli matrices

**Question.** Can every $2\times2$ Hermitian matrix be built from four fixed ones?

**You need:** 18.3, 6.5. **You get:** the basis of the qubit.

## The picture

$H = aI + xX + yY + zZ$ has eigenvalues $a \pm |(x,y,z)|$: the traceless part is an arrow in space.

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
def showmc(A, digits=4):
    """A complex matrix, one row per line, with the columns aligned."""
    text = [[cx(x, digits) for x in row] for row in np.asarray(A)]
    width = [max(len(row[j]) for row in text) for j in range(len(text[0]))]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
plt.figure(figsize=(7, 6))
ax = space(1.2, 25, -50)
arrow3(ax, [1, 0, 0], BLUE, label='X'); arrow3(ax, [0, 1, 0], ORANGE, label='Y'); arrow3(ax, [0, 0, 1], GREEN, label='Z')
arrow3(ax, [0.6, 0, 0.8], BLACK, label='0.6 X + 0.8 Z')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$X = \begin{bmatrix}0&1\\1&0\end{bmatrix},\ Y = \begin{bmatrix}0&-i\\i&0\end{bmatrix},\ Z = \begin{bmatrix}1&0\\0&-1\end{bmatrix} \tag{1}$$

$$X^2 = Y^2 = Z^2 = I, \qquad XY = iZ = -YX \tag{2}$$

## Compute

```python
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]])
print('XY =\n' + showmc(X @ Y))
H = 0.6 * X + 0.8 * Z
print(f'eigenvalues of 0.6 X + 0.8 Z: {show(eig_sorted(H)[0].real, 4)}')
```

```text
XY =
[ i   0 ]
[ 0  -i ]
eigenvalues of 0.6 X + 0.8 Z: [1 -1]
```

## Check

```python
def same(p, q):
    return np.abs(p - q).max() < 1e-12

one = np.eye(2)
check(same(X @ X, one) and same(Y @ Y, one) and same(Z @ Z, one), 'squares')
check(same(X @ Y, 1j * Z) and same(Y @ X, -1j * Z), 'XY = iZ')
G = np.array([[3, 1 - 2j], [1 + 2j, -1]])
parts = [np.trace(P @ G) / 2 for P in (one, X, Y, Z)]
rebuilt = parts[0] * one + parts[1] * X + parts[2] * Y + parts[3] * Z
check(same(rebuilt, G) and all(abs(c.imag) < 1e-12 for c in parts), 'real coefficients rebuild H')
print('a basis of four')
```

```text
a basis of four
```

### Answer

Yes: $I, X, Y, Z$, with real coefficients $\tfrac12\operatorname{tr}(PH)$.

## Limits

This basis is for dimension 2; $n$ qubits use their tensor products (25.2).

## Exercises

1. Eigenvectors of $Z$?
2. $\operatorname{tr}X$, $\det X$?

### Solutions

1. $(1,0)$ and $(0,1)$.
2. 0 and $-1$.

## Summary

- A Hermitian $2\times2$ is a number plus an arrow in space.
