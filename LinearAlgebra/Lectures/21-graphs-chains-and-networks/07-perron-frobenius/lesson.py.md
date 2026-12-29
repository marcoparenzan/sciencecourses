# 21.7 Non-negative matrices: Perron-Frobenius

**Question.** Must a matrix with positive entries have a positive eigenvector?

**You need:** 13.8. **You get:** the theorem behind rankings and populations.

## The picture

The positive quadrant is mapped inside itself, narrower each time.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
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
A = np.array([[2, 1], [1, 3]])
plt.figure(figsize=(6, 6))
u, v = np.array([1, 0]), np.array([0, 1])
for color, k in ((GRAY, 0), (BLUE, 1), (ORANGE, 2), (GREEN, 3)):
    a = np.linalg.matrix_power(A, k) @ u
    b = np.linalg.matrix_power(A, k) @ v
    arrow(a / np.linalg.norm(a), color, label=f'after {k}'); arrow(b / np.linalg.norm(b), color)
plt.axis('equal'); plt.xlim(-0.1, 1.3); plt.ylim(-0.1, 1.3); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For a matrix with all entries positive:

1. the spectral radius is itself an eigenvalue, simple and strictly larger in size than the others;
2. its eigenvector can be taken positive;
3. no other eigenvector is positive.

$$\min_i \sum_j a_{ij} \le \rho(A) \le \max_i \sum_j a_{ij} \tag{1}$$

## Compute

```python
w, V = eig_sorted(A)
print(f'eigenvalues {cx(w)}')
print('eigenvectors:\n' + showmc(V))
```

```text
eigenvalues [3.618  1.382]
eigenvectors:
[ 0.5257   0.8507 ]
[ 0.8507  -0.5257 ]
```

## Check

```python
check(V[0, 0].real > 0 and V[1, 0].real > 0 and V[0, 1].real * V[1, 1].real < 0, 'one positive, one mixed')
check(3 <= w[0].real <= 4 and abs(w[0]) > abs(w[1]), 'between the row sums')
print('Perron eigenvalue')
```

```text
Perron eigenvalue
```

### Answer

Yes, exactly one up to scale, belonging to the largest eigenvalue.

## Limits

With zeros allowed one needs the matrix to be irreducible, and for strict dominance also aperiodic.

## Exercises

1. $\rho$ of a stochastic matrix?
2. Does $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ have a strictly dominant eigenvalue?

### Solutions

1. 1.
2. No: $1$ and $-1$.

## Summary

- Positivity guarantees a leading, positive direction.
