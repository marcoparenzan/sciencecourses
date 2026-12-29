# 13.3 Trace and determinant

**Question.** A $2\times2$ matrix has trace 6 and determinant 8. What are its eigenvalues?

**You need:** 13.2. **You get:** two quick checks, and a map of all $2\times2$ behaviour.

## The picture

The sign of $(\mathrm{tr})^2 - 4\det$ separates real from complex eigenvalues.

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
tr = np.linspace(-7, 7, 141)
plt.figure(figsize=(7, 5))
plt.plot(tr, tr**2 / 4, color=BLUE, linewidth=2, label='det = tr²/4')
plt.plot([6], [8], 'o', color=BLACK, markersize=8, label='the matrix of the question')
plt.text(-2, 9, 'complex pair'); plt.text(0.5, -3, 'real, opposite signs')
plt.xlabel('trace'); plt.ylabel('determinant'); plt.grid(True); plt.legend(loc='lower left'); plt.ylim(-5, 12)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Comparing coefficients in $\prod(\lambda - \lambda_k)$ with $\det(\lambda I - A)$:

$$\operatorname{tr}A = \sum_k \lambda_k, \qquad \det A = \prod_k \lambda_k \tag{1}$$

For $2\times2$, $\lambda = \tfrac12\left(\mathrm{tr} \pm \sqrt{\mathrm{tr}^2 - 4\det}\right)$.

## Compute

```python
print(f'from trace and determinant: {cx(np.roots([1, -6, 8]))}')
A = np.array([[3, 1], [1, 3]])
print(f'one such matrix: trace {np.trace(A)}, det {num(np.linalg.det(A))}, eigenvalues {cx(eig_sorted(A)[0])}')
```

```text
from trace and determinant: [4  2]
one such matrix: trace 6, det 8, eigenvalues [4  2]
```

## Check

```python
rng = np.random.default_rng(2)
B = rng.standard_normal((4, 4))
w = eig_sorted(B)[0]
check(abs(w.sum() - np.trace(B)) < 1e-9, 'sum is the trace')
check(abs(np.prod(w) - np.linalg.det(B)) < 1e-9, 'product is the determinant')
check(abs(eig_sorted(A)[0][0].real - 4) < 1e-9 and abs(eig_sorted(A)[0][1].real - 2) < 1e-9, '4 and 2')
print('verified on a random 4x4 as well')
```

```text
verified on a random 4x4 as well
```

### Answer

4 and 2.

## Limits

Trace and determinant do not fix the matrix, nor its eigenvectors. For $n > 2$ they do not even fix the eigenvalues.

## Exercises

1. Eigenvalues with trace 0 and determinant 1?
2. One eigenvalue of a $2\times2$ is 3, the trace is 1: the other?

### Solutions

1. $\pm i$.
2. $-2$.

## Summary

- Trace is the sum, determinant the product of the eigenvalues.
