# 13.10 Eigenvectors of maps on functions

**Question.** Which functions does the second derivative only rescale, if they vanish at 0 and $\pi$?

**You need:** 13.1, 6.7. **You get:** eigenfunctions, computed with a matrix.

## The picture

Sample a function at $n$ points: $-d^2/dx^2$ becomes a matrix with 2 on the diagonal and $-1$ beside it.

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
n = 50
h = np.pi / (n + 1)
x = (np.arange(n) + 1) * h
D = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / (h * h)
values, vectors = eig_sorted(D)
values, vectors = values.real, vectors.real
plt.figure(figsize=(8, 4.5))
for k, color in zip((1, 2, 3), (BLUE, ORANGE, '#1b9e5a')):
    plt.plot(x, vectors[:, n - k], color=color, linewidth=2, label=f'mode {k}')
plt.plot([0, np.pi], [0, 0], color=GRAY); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$-\frac{d^2}{dx^2}\sin kx = k^2 \sin kx, \qquad \sin k0 = \sin k\pi = 0 \tag{1}$$

The eigenvalues are $1, 4, 9, \dots$ and the eigenvectors are sines: the shapes of a vibrating string.

## Compute

```python
smallest = np.array([values[n - 1 - k] for k in range(4)])
print(f'smallest eigenvalues of the matrix: {show(smallest, 3)}')
```

```text
smallest eigenvalues of the matrix: [1 3.995 8.974 15.919]
```

## Check

```python
check((np.abs(smallest - [1, 4, 9, 16]) / [1, 4, 9, 16]).max() < 0.01, 'close to k^2')
mode2 = vectors[:, n - 2]
sine = np.sin(2 * x)
check(abs(abs(mode2 @ sine) / np.linalg.norm(sine) - 1) < 1e-9, 'mode 2 is sin 2x')
print('sines')
```

```text
sines
```

### Answer

$\sin kx$, rescaled by $-k^2$.

## Limits

The matrix only approximates the derivative: high modes are increasingly wrong.

## Exercises

1. Eigenfunctions of $d/dx$ with no boundary condition?
2. Why does the boundary condition matter?

### Solutions

1. $e^{\lambda x}$, for every $\lambda$.
2. It selects which values of $\lambda$ are allowed.

## Summary

- Functions have eigenvectors too; differential operators become matrices.
