# 16.9 Small vibrations and normal modes

**Question.** A heavy and a light mass on three springs: what are the frequencies?

**You need:** 15.8, 16.5. **You get:** the generalised problem $Kv = \omega^2 Mv$.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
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
K = np.array([[2, -1], [-1, 2]])
m = [4, 1]
half = np.diag([1 / np.sqrt(m[0]), 1 / np.sqrt(m[1])])
values, y = eig_sorted(half @ K @ half)
values, y = values.real, y.real
v = half @ y
plt.figure(figsize=(8, 4))
for k in range(2):
    plt.subplot(1, 2, k + 1)
    shape = v[:, k] / np.abs(v[:, k]).max()
    plt.bar([1, 2], shape, color=ORANGE if k == 0 else BLUE)
    plt.ylim(-1.1, 1.1); plt.title(f'ω = {num(np.sqrt(values[k]), 3)}')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$M x'' = -Kx \;\Rightarrow\; Kv = \omega^2 M v \tag{1}$$

With $y = M^{1/2}v$ it becomes an ordinary symmetric problem $M^{-1/2}KM^{-1/2}y = \omega^2 y$. The modes are orthogonal **in the inner product of the masses**: $v_1^\mathsf{T}Mv_2 = 0$.

## Compute

```python
print(f'omega^2 = {show(values, 4)}')
print('shapes (columns):\n' + showm(v))
M = np.array([[4, 0], [0, 1]])
print(f'v1^T M v2 = {num(v[:, 0] @ M @ v[:, 1], 10)}')
```

```text
omega^2 = [2.1514 0.3486]
shapes (columns):
[ -0.1449  0.4785 ]
[  0.9571  0.2898 ]
v1^T M v2 = 0
```

## Check

```python
for k in range(2):
    check(np.linalg.norm(K @ v[:, k] - values[k] * (M @ v[:, k])) < 1e-9, 'K v = w^2 M v')
check(abs(v[:, 0] @ M @ v[:, 1]) < 1e-9, 'M-orthogonal')
print('two modes')
```

```text
two modes
```

### Answer

$\omega^2 = (5 \pm \sqrt{13})/4$, so $\omega \approx 1.467$ (opposite) and $0.591$ (together).

## Limits

Small swings only; real springs stiffen and damping couples the modes.

## Exercises

1. Which mode moves mainly the light mass?
2. Both masses 1: the frequencies?

### Solutions

1. The fast one.
2. 1 and $\sqrt3$.

## Summary

- Mass and stiffness, both symmetric, give real frequencies and independent modes.
