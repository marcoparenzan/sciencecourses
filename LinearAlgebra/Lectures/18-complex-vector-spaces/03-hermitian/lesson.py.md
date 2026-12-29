# 18.3 Hermitian matrices

**Question.** What are the eigenvalues of $\begin{bmatrix}2&-i\\i&2\end{bmatrix}$?

**You need:** 18.2, 16.1. **You get:** complex matrices with real spectrum.

## The picture

The value $\langle v, Hv\rangle$ is real for every $v$. Over states $v = (\cos\frac\theta2, i\sin\frac\theta2)$:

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
H = np.array([[2, -1j], [1j, 2]])
th = np.linspace(0, 360, 361)

def quotient(d):
    v = np.array([np.cos(np.radians(d) / 2), 1j * np.sin(np.radians(d) / 2)])
    return np.vdot(v, H @ v).real

values = np.array([quotient(d) for d in th])
plt.figure(figsize=(8, 4))
plt.plot(th, values, color=BLUE, linewidth=2); plt.xlabel('θ, degrees'); plt.ylabel('<v, H v>')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$H$ is **Hermitian** when $H^\dagger = H$. Then $\langle v, Hv\rangle$ is real, the eigenvalues are real, and eigenvectors of different eigenvalues are orthogonal: the proofs of 16.1 with $\dagger$ for $\mathsf T$.

## Compute

```python
w, V = eig_sorted(H)
w = w.real
print(f'eigenvalues {show(w, 4)}')
print('eigenvectors =\n' + showmc(V))
```

```text
eigenvalues [3 1]
eigenvectors =
[  0.7071    0.7071 ]
[ 0.7071i  -0.7071i ]
```

## Check

```python
check(abs(w[0] - 3) < 1e-9 and abs(w[1] - 1) < 1e-9, '3 and 1')
check(abs(np.vdot(V[:, 0], V[:, 1])) < 1e-9, 'orthogonal')
check(abs(values.max() - 3) < 1e-9 and abs(values.min() - 1) < 1e-9, 'range of the quotient')
print('3 and 1')
```

```text
3 and 1
```

### Answer

3 and 1.

## Limits

Symmetric with complex entries is not Hermitian and need not have real eigenvalues.

## Exercises

1. Diagonal of a Hermitian matrix?
2. Is $iH$ Hermitian?

### Solutions

1. Real.
2. No: it is anti-Hermitian.

## Summary

- Hermitian: real eigenvalues, orthonormal eigenvectors. These are the observables of quantum mechanics.
