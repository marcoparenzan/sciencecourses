# 18.5 Normal matrices and the spectral theorem

**Question.** Which matrices have an orthonormal basis of eigenvectors?

**You need:** 18.3, 18.4. **You get:** the general spectral theorem.

## The picture

Hermitian eigenvalues lie on the real line, unitary on the circle, normal ones anywhere.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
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
N = np.array([[1j, -1], [1, 1j]])
plt.figure(figsize=(6, 6))
circle()
for z in eig_sorted(np.array([[2, -1j], [1j, 2]]))[0]:
    plt.plot([z.real], [z.imag], 'o', color=BLUE, markersize=9)
for z in eig_sorted(N)[0]:
    plt.plot([z.real], [z.imag], 'o', color=ORANGE, markersize=9)
plt.text(1.1, 0.15, 'Hermitian: real'); plt.text(0.1, 2.1, 'a normal one')
plt.axis('equal'); plt.xlim(-1.5, 3.5); plt.ylim(-1.5, 2.5); plt.grid(True)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A = U\Lambda U^\dagger \text{ with unitary } U \iff A^\dagger A = AA^\dagger \tag{1}$$

Such $A$ is **normal**: Hermitian, anti-Hermitian and unitary matrices are cases.

## Compute

```python
w, V = eig_sorted(N)
print(f'eigenvalues of N {cx(w)}')
print('V† V =\n' + showmc(V.conj().T @ V))

def gap(M):
    return np.abs(M.conj().T @ M - M @ M.conj().T).max()

shear = np.array([[1, 1], [0, 1]])
print(f'commutator of N: {num(gap(N), 2)}, of a shear: {num(gap(shear), 2)}')
```

```text
eigenvalues of N [2i  0]
V† V =
[ 1  0 ]
[ 0  1 ]
commutator of N: 0, of a shear: 1
```

## Check

```python
check(gap(N) < 1e-12 and gap(shear) > 0.5, 'normal and not')
check(np.abs(V.conj().T @ V - np.eye(2)).max() < 1e-9, 'orthonormal eigenvectors')
print('normal matrices diagonalise unitarily')
```

```text
normal matrices diagonalise unitarily
```

### Answer

The normal ones, $A^\dagger A = AA^\dagger$.

## Limits

A matrix can be diagonalisable without being normal: the basis is then skew.

## Exercises

1. Is a shear normal?
2. A normal matrix with all eigenvalues real is?

### Solutions

1. No.
2. Hermitian.

## Summary

- Normal = orthonormal eigenbasis.
