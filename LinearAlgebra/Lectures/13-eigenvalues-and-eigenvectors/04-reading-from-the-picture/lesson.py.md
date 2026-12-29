# 13.4 Reading eigenvalues from the picture

**Question.** Without computing: what are the eigenvalues of a projection, a mirror, a shear and a stretch?

**You need:** 13.1, 2.3. **You get:** eigenvalues from geometry.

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
```

```python
cases = [('stretch', np.array([[2, 0], [0, 0.5]])), ('shear', np.array([[1, 1], [0, 1]])),
         ('projection', np.array([[0.5, 0.5], [0.5, 0.5]])), ('mirror', np.array([[0, 1], [1, 0]]))]
t = np.linspace(0, 2 * np.pi, 121)
ring = np.array([np.cos(t), np.sin(t)])
plt.figure(figsize=(8, 8))
for k, (name, M) in enumerate(cases):
    plt.subplot(2, 2, k + 1)
    image = M @ ring
    plt.plot(ring[0], ring[1], color=GRAY)
    plt.plot(image[0], image[1], color=BLUE, linewidth=2)
    w, v = eig_sorted(M)
    for j in range(2):
        arrow(w[j].real * v[:, j].real, ORANGE if j == 0 else '#1b9e5a')
    plt.axis('equal'); plt.xlim(-2.2, 2.2); plt.ylim(-2.2, 2.2); plt.title(name)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

- Stretch $\mathrm{diag}(a,b)$: $a, b$, along the axes.
- Projection, $P^2 = P$: $\lambda^2 = \lambda$, so $\lambda \in \{1, 0\}$ (kept and flattened).
- Mirror, $H^2 = I$: $\lambda \in \{1, -1\}$ (in the mirror and across it).
- Shear: only $\lambda = 1$, with **one** direction.

## Compute

```python
for name, M in cases:
    print(f'{name:<10} {cx(eig_sorted(M)[0])}')
```

```text
stretch    [2  0.5]
shear      [1  1]
projection [1  0]
mirror     [1  -1]
```

## Check

```python
expected = [[2, 0.5], [1, 1], [1, 0], [1, -1]]
for (name, M), values in zip(cases, expected):
    check(np.abs(eig_sorted(M)[0].real - values).max() < 1e-7, name)
check(np.linalg.matrix_rank(cases[1][1] - np.eye(2)) == 1, 'the shear keeps one direction only')
print('all four read from the picture')
```

```text
all four read from the picture
```

### Answer

Projection: 1 and 0. Mirror: 1 and $-1$. Shear: 1 twice. Stretch: its two factors.

## Limits

The picture shows real directions only; a rotation shows none (13.5).

## Exercises

1. Eigenvalues of the projection onto a plane in space?
2. Of the mirror in that plane?

### Solutions

1. $1, 1, 0$.
2. $1, 1, -1$.

## Summary

- $P^2 = P$ forces 0 and 1; $H^2 = I$ forces $\pm1$.
