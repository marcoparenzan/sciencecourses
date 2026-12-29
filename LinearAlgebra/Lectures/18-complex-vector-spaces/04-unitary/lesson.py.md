# 18.4 Unitary matrices

**Question.** Which complex matrices keep all lengths?

**You need:** 18.2, 10.2. **You get:** the complex rotations.

## The picture

The eigenvalues of a unitary matrix lie on the unit circle.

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
s = np.sqrt(0.5)
U = np.array([[s, 1j * s], [1j * s, s]])
w = eig_sorted(U)[0]
plt.figure(figsize=(6, 6))
circle()
for z in w:
    arrow([z.real, z.imag], BLUE)
plt.axis('equal'); plt.xlim(-1.3, 1.3); plt.ylim(-1.3, 1.3); plt.grid(True); plt.title('eigenvalues')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$U$ is **unitary** when $U^\dagger U = I$. Then $\langle Uu, Uv\rangle = \langle u, v\rangle$, and each eigenvalue has $|\lambda| = 1$. Every unitary is $e^{iH}$ with $H$ Hermitian.

## Compute

```python
print('U† U =\n' + showmc(U.conj().T @ U))
print(f'eigenvalues {cx(w)}')
v = np.array([3, 4j])
print(f'|v| = {num(np.linalg.norm(v))}, |U v| = {num(np.linalg.norm(U @ v))}')
```

```text
U† U =
[ 1  0 ]
[ 0  1 ]
eigenvalues [0.7071+0.7071i  0.7071-0.7071i]
|v| = 5, |U v| = 5
```

## Check

```python
from scipy.linalg import expm
H = np.array([[0, np.pi / 4], [np.pi / 4, 0]])
check(np.abs(expm(1j * H) - U).max() < 1e-9, 'U = e^(iH)')
check(np.all(np.abs(np.abs(w) - 1) < 1e-9) and abs(np.linalg.norm(U @ v) - 5) < 1e-9, 'lengths kept')
print('unitary')
```

```text
unitary
```

### Answer

The unitary ones: $U^\dagger U = I$.

## Limits

Lengths are kept in the chosen inner product only.

## Exercises

1. Is a real orthogonal matrix unitary?
2. $|\det U|$?

### Solutions

1. Yes.
2. 1.

## Summary

- Unitary = length-preserving = exponential of $i$ times Hermitian.
