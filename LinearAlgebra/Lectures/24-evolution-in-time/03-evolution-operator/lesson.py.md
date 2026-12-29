# 24.3 U(t) = e^(−iHt/ħ)

**Question.** What is $U(t)$ for $H = \tfrac12\omega Z + \tfrac12\Omega X$?

**You need:** 24.2, 15.5, 18.9. **You get:** the solution as one matrix.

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
X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
H = 0.5 * Z + 0.5 * X
start = np.array([1, 0])
path = np.array([bloch(expm(-1j * t * H) @ start) for t in np.linspace(0, 2 * np.pi / np.sqrt(2), 120)])
plt.figure(figsize=(7, 6))
ax = bloch_sphere(22, -40)
ax.plot(path[:, 0], path[:, 1], path[:, 2], color=BLUE, linewidth=2)
s = np.sqrt(0.5)
arrow3(ax, [s, 0, s], ORANGE, label='axis of H')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$U(t) = e^{-iHt/\hbar} \tag{1}$$

For $H = \tfrac12\,\Omega_R\,(n\cdot\sigma)$ with a unit vector $n$, since $(n\cdot\sigma)^2 = I$:

$$U(t) = \cos\tfrac{\Omega_Rt}{2}\,I - i\sin\tfrac{\Omega_Rt}{2}\,(n\cdot\sigma) \tag{2}$$

a rotation of the Bloch sphere about $n$ by the angle $\Omega_R t$.

## Compute

```python
time, rabi = 1.7, np.sqrt(2)
n = s * (X + Z)
formula = np.cos(rabi * time / 2) * np.eye(2) - 1j * np.sin(rabi * time / 2) * n
U = expm(-1j * time * H)
print('U =\n' + showmc(U))
```

```text
U =
[ 0.3604-0.6596i        -0.6596i ]
[       -0.6596i  0.3604+0.6596i ]
```

## Check

```python
check(np.abs(U - formula).max() < 1e-12, 'formula (2)')
check(np.abs(U.conj().T @ U - np.eye(2)).max() < 1e-12, 'unitary')
print('a rotation about (1,0,1)')
```

```text
a rotation about (1,0,1)
```

### Answer

Formula (2) with $n = (1,0,1)/\sqrt2$ and $\Omega_R = \sqrt{\omega^2+\Omega^2}$.

## Limits

$e^{-i(H_1+H_2)t} \ne e^{-iH_1t}e^{-iH_2t}$ when they do not commute (15.11).

## Exercises

1. $U(2\pi/\Omega_R)$?
2. $U(s)U(t)$?

### Solutions

1. $-I$: a full turn of the sphere flips the sign of the vector.
2. $U(s+t)$.

## Summary

- The Hamiltonian is the generator; its exponential is the motion.
