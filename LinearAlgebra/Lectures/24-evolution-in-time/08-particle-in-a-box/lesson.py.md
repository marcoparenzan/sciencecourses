# 24.8 From a chain of sites to the particle in a box

**Question.** Which energies can a particle confined to a segment have?

**You need:** 24.4, 13.10. **You get:** quantisation from a matrix.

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
```

```python
n = 120
L = 1
h = L / (n + 1)
x = np.arange(1, n + 1) * h
H = np.zeros((n, n))
for i in range(n):
    H[i, i] = 1 / (h * h)
    if i > 0:
        H[i, i - 1] = H[i - 1, i] = -0.5 / (h * h)
E, V = np.linalg.eigh(H)
plt.figure(figsize=(8, 4.5))
for k, color in zip((1, 2, 3), (BLUE, ORANGE, GREEN)):
    plt.plot(x, V[:, k - 1] ** 2 / h, color=color, linewidth=2, label=f'level {k}')
plt.xlabel('x'); plt.ylabel('probability density'); plt.legend(loc='upper right'); plt.ylim(0, 3)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $\hbar = m = 1$, $H = -\tfrac12 d^2/dx^2$ on $[0, L]$ with $\psi = 0$ at the ends:

$$E_k = \frac{k^2\pi^2}{2L^2}, \qquad \psi_k = \sqrt{2/L}\,\sin\frac{k\pi x}{L} \tag{1}$$

The matrix is a chain of sites, each coupled to its neighbours.

## Compute

```python
levels = np.arange(1, 5)
print(f'matrix: {show(E[:4], 2)}')
print(f'exact:  {show(levels * levels * np.pi * np.pi / 2, 2)}')
```

```text
matrix: [4.93 19.73 44.39 78.89]
exact:  [4.93 19.74 44.41 78.96]
```

## Check

```python
for k in range(1, 5):
    check(abs(E[k - 1] / (k * k * np.pi * np.pi / 2) - 1) < 0.002, 'k^2')
print('discrete energies, growing as k^2')
```

```text
discrete energies, growing as k^2
```

### Answer

Only $E_k = k^2\pi^2/2L^2$, that is $\hbar^2k^2\pi^2/2mL^2$.

## Limits

The matrix has finitely many sites: only levels far below the highest are accurate.

## Exercises

1. Effect of doubling $L$?
2. Nodes of level $k$ inside the box?

### Solutions

1. Energies divided by 4.
2. $k - 1$.

## Summary

- Confinement selects the waves that fit.
