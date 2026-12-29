# 25.7 Quantum gates as matrices

**Question.** Is there a gate which, applied twice, is NOT?

**You need:** 25.2, 24.7. **You get:** circuits as matrix products.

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
def space(radius=3, elevation=22, azimuth=-60, cell=(1, 1, 1)):
    """3-D axes: a box of half side radius, seen from this direction."""
    ax = plt.subplot(*cell, projection='3d')
    ax.set_xlim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_ylim(-radius * 4 / 3, radius * 4 / 3)
    ax.set_zlim(-radius, radius)
    ax.view_init(elevation, azimuth)
    return ax
def arrow3(ax, v, color=BLUE, label=None, width=2):
    ax.quiver(0, 0, 0, v[0], v[1], v[2], color=color, label=label, linewidth=width)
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
def bloch(state):
    """The point of the Bloch sphere of a qubit state (a vector) or of a density matrix."""
    s = np.asarray(state, dtype=complex)
    rho = s if s.ndim == 2 else np.outer(s, s.conj()) / np.vdot(s, s).real
    return np.array([2 * rho[1, 0].real, 2 * rho[1, 0].imag, (rho[0, 0] - rho[1, 1]).real])
def bloch_sphere(elevation=20, azimuth=-55):
    """3-D axes with the unit sphere: equator, two meridians, the three axes, |0> up and |1> down."""
    ax = space(1.1, elevation, azimuth)
    t = np.linspace(0, 2 * np.pi, 121)
    zero, c, s = 0 * t, np.cos(t), np.sin(t)
    ax.plot(c, s, zero, color=GRAY, linewidth=1)
    ax.plot(c, zero, s, color=GRAY, linewidth=0.6)
    ax.plot(zero, c, s, color=GRAY, linewidth=0.6)
    ax.plot([-1, 1], [0, 0], [0, 0], color=GRAY, linewidth=0.6)
    ax.plot([0, 0], [-1, 1], [0, 0], color=GRAY, linewidth=0.6)
    ax.plot([0, 0], [0, 0], [-1, 1], color=GRAY, linewidth=0.6)
    ax.text(0, 0, 1.15, '|0⟩'); ax.text(0, 0, -1.25, '|1⟩'); ax.text(1.25, 0, 0, 'x'); ax.text(0, 1.25, 0, 'y')
    return ax
```

```python
from scipy.linalg import expm
root = np.array([[0.5 + 0.5j, 0.5 - 0.5j], [0.5 - 0.5j, 0.5 + 0.5j]])
X = np.array([[0, 1], [1, 0]])
start = np.array([1, 0])
path = np.array([bloch(expm(-1j * t / 2 * X) @ start) for t in np.linspace(0, np.pi, 60)])
plt.figure(figsize=(7, 6))
ax = bloch_sphere()
ax.plot(path[:, 0], path[:, 1], path[:, 2], color=BLUE, linewidth=2)
arrow3(ax, [0, 0, 1], BLACK, label='start'); arrow3(ax, bloch(root @ start), ORANGE, label='after one √X')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

| Gate | Matrix | On the sphere |
|---|---|---|
| $X$ | $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ | half turn about $x$ |
| $H$ | $\tfrac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ | swaps $x$ and $z$ |
| $T$ | $\mathrm{diag}(1, e^{i\pi/4})$ | $45^\circ$ about $z$ |
| CNOT | flips the target if the control is 1 | (two qubits) |

$H$, $T$ and CNOT approximate every unitary.

## Compute

```python
print('√X =\n' + showmc(root))
print('√X √X =\n' + showmc(root @ root))
```

```text
√X =
[ 0.5+0.5i  0.5-0.5i ]
[ 0.5-0.5i  0.5+0.5i ]
√X √X =
[ 0  1 ]
[ 1  0 ]
```

## Check

```python
check(np.abs(root @ root - X).max() < 1e-12, 'X')
check(np.abs(root.conj().T @ root - np.eye(2)).max() < 1e-12, 'unitary')
print('square root of NOT')
```

```text
square root of NOT
```

### Answer

Yes, $\sqrt X$: a quarter turn of the sphere. No classical gate does that.

## Limits

Real gates are noisy; long circuits need error correction.

## Exercises

1. $HZH$?
2. $T^2$?

### Solutions

1. $X$.
2. $\mathrm{diag}(1, i)$, the phase gate $S$.

## Summary

- A circuit is a product of unitaries.
