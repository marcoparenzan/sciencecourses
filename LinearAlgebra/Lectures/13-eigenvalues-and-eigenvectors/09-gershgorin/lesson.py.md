# 13.9 Gershgorin's discs

**Question.** Without computing eigenvalues, can $\begin{bmatrix}5&1&0\\1&-4&1\\0&1&8\end{bmatrix}$ be singular?

**You need:** 13.2, 12.2. **You get:** bounds on eigenvalues at a glance.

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
```

```python
A = np.array([[5, 1, 0], [1, -4, 1], [0, 1, 8]])
radius = np.abs(A).sum(axis=1) - np.abs(np.diag(A))
w = eig_sorted(A)[0]
plt.figure(figsize=(9, 4))
for i in range(3):
    circle(radius[i], (A[i, i], 0), BLUE)
plt.plot(w.real, w.imag, 'o', color=BLACK, label='eigenvalues')
plt.plot([0], [0], 'x', color=ORANGE, markersize=10, label='zero')
plt.axis('equal'); plt.xlim(-5, 11); plt.ylim(-3, 3); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Every eigenvalue lies in some disc

$$|\lambda - a_{ii}| \le r_i = \sum_{j \ne i} |a_{ij}| \tag{1}$$

(take the largest component of the eigenvector in row $i$ of $Ax = \lambda x$). If no disc reaches 0, the matrix is invertible: this is **diagonal dominance**.

## Compute

```python
print(f'centres 5, -4, 8; radii {show(radius, 2)}')
print(f'eigenvalues {cx(w, 3)}')
```

```text
centres 5, -4, 8; radii [1 2 1]
eigenvalues [8.085  5.106  -4.191]
```

## Check

```python
for z in w:
    check(any(abs(z - A[i, i]) <= radius[i] + 1e-9 for i in range(3)), 'in a disc')
check(all(abs(A[i, i]) > radius[i] for i in range(3)) and abs(np.linalg.det(A)) > 1, 'invertible')
print('0 is outside every disc')
```

```text
0 is outside every disc
```

### Answer

No: zero lies outside all three discs.

## Limits

A disc reaching 0 decides nothing: the matrix may still be invertible.

## Exercises

1. Discs of a diagonal matrix?
2. The same bound with columns?

### Solutions

1. Points: the eigenvalues themselves.
2. Also true, since $A^\mathsf{T}$ has the same eigenvalues.

## Summary

- Eigenvalues stay near the diagonal when the rest is small.
