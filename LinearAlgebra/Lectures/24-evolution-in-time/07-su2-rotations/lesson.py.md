# 24.7 SU(2) and rotations of space

**Question.** What happens to a spin after a rotation by $360^\circ$?

**You need:** 24.3, 15.10. **You get:** the two-to-one link between $2\times2$ unitaries and rotations.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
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
def showmc(A, digits=4):
    """A complex matrix, one row per line, with the columns aligned."""
    text = [[cx(x, digits) for x in row] for row in np.asarray(A)]
    width = [max(len(row[j]) for row in text) for j in range(len(text[0]))]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
t = np.linspace(0, 720, 361)
plt.figure(figsize=(8, 4.5))
plt.plot(t, np.cos(np.radians(t) / 2), color=BLUE, linewidth=2, label='spin amplitude: period 720°')
plt.plot(t, np.cos(np.radians(t)), color=ORANGE, linewidth=2, label='vector component: period 360°')
plt.xlabel('angle, degrees'); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The rotation by $\theta$ about $n$ acts on spinors by

$$U = e^{-i\theta\, n\cdot\sigma/2} \tag{1}$$

and on the Bloch vector by the $3\times3$ rotation $R$ with $U(v\cdot\sigma)U^\dagger = (Rv)\cdot\sigma$. $U$ and $-U$ give the same $R$.

## Compute

```python
from scipy.linalg import expm
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]])
sigma = [X, Y, Z]
n = np.array([1, 1, 1]) / np.sqrt(3)
G = n[0] * X + n[1] * Y + n[2] * Z

def U(theta):
    return expm(-1j * theta / 2 * G)

def R(u):
    r = np.zeros((3, 3))
    for j in range(3):
        turned = u @ sigma[j] @ u.conj().T
        for i in range(3):
            r[i, j] = np.trace(sigma[i] @ turned).real / 2
    return r

print('R for 120 degrees =\n' + showm(R(U(2 * np.pi / 3))))
print('U(2 pi) =\n' + showmc(U(2 * np.pi)))
```

```text
R for 120 degrees =
[ 0  0  1 ]
[ 1  0  0 ]
[ 0  1  0 ]
U(2 pi) =
[ -1   0 ]
[  0  -1 ]
```

## Check

```python
check(U(2 * np.pi)[0, 0].real < -0.999999, '-I after one turn')
check(abs(U(4 * np.pi)[0, 0] - 1) < 1e-9, 'I after two')
check(np.abs(R(U(2 * np.pi / 3)) - np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])).max() < 1e-9, 'axes permuted')
print('two unitaries for each rotation')
```

```text
two unitaries for each rotation
```

### Answer

Its state vector changes sign; only after $720^\circ$ does it return.

## Limits

The sign is invisible on one isolated spin; it shows in interference with a part that was not rotated.

## Exercises

1. $U(\pi)$ about $z$?
2. $\det U$?

### Solutions

1. $-iZ$.
2. 1.

## Summary

- $2\times2$ unitaries of determinant 1 cover the rotations twice.
