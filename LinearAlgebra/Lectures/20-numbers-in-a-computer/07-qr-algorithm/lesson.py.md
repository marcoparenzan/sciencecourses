# 20.7 The QR algorithm for eigenvalues

**Question.** How are all the eigenvalues of a matrix actually computed?

**You need:** 10.4, 14.7. **You get:** the workhorse behind `Eig`.

## The picture

The entries below the diagonal shrink step by step.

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
```

```python
def qr_steps(M):
    n = M.shape[0]
    q = np.zeros((n, n))
    r = np.zeros((n, n))
    for j in range(n):
        v = M[:, j].copy()
        for i in range(j):
            r[i, j] = q[:, i] @ v
            v = v - r[i, j] * q[:, i]
        r[j, j] = np.linalg.norm(v)
        q[:, j] = v / r[j, j]
    return q, r

A = np.array([[4.0, 1, 1], [1, 3, 1], [1, 1, 1]])
T = A
below = []
for k in range(30):
    Q, R = qr_steps(T)
    T = R @ Q
    below.append(max(abs(T[1, 0]), abs(T[2, 0]), abs(T[2, 1])))
plt.figure(figsize=(8, 4.5))
plt.semilogy(np.arange(1, 31), below, 'o-', color=BLUE, label='largest entry below the diagonal')
plt.xlabel('step'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A_k = Q_kR_k, \qquad A_{k+1} = R_kQ_k = Q_k^\mathsf{T}A_kQ_k \tag{1}$$

Every $A_k$ is similar to $A$, and they tend to triangular (Schur) form. Real codes add shifts and first reduce to nearly triangular shape.

## Compute

```python
diagonal = np.diag(T)
values = eig_sorted(A)[0]
print(f'diagonal after 30 steps {show(diagonal, 6)}')
print(f'Eig                     {cx(values, 6)}')
```

```text
diagonal after 30 steps [5.08613 2.428007 0.485863]
Eig                     [5.08613  2.428007  0.485863]
```

## Check

```python
check(np.abs(diagonal - values.real).max() < 1e-6, 'eigenvalues on the diagonal')
check(below[-1] < 1e-6, 'triangular')
print('similarity steps reveal the spectrum')
```

```text
similarity steps reveal the spectrum
```

### Answer

By factoring $A = QR$, multiplying back as $RQ$, and repeating.

## Limits

Without shifts, convergence is slow when two eigenvalues have nearly the same size.

## Exercises

1. Why does (1) keep the eigenvalues?
2. Why no finite algorithm in general?

### Solutions

1. It is a similarity.
2. It would solve polynomials of degree 5 and more by formulae.

## Summary

- Eigenvalues are found by iteration, never by the polynomial.
