# 24.5 Precession on the Bloch sphere

**Question.** A spin along $x$ sits in a magnetic field along $z$. What does it do?

**You need:** 24.3, 23.5. **You get:** Larmor precession.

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
Z = np.array([[1, 0], [0, -1]])
s, omega = np.sqrt(0.5), 1
start = np.array([s, s])                       # along x
path = np.array([bloch(expm(-1j * omega * t / 2 * Z) @ start) for t in np.linspace(0, 1.6 * np.pi, 100)])
plt.figure(figsize=(7, 6))
ax = bloch_sphere()
ax.plot(path[:, 0], path[:, 1], path[:, 2], color=BLUE, linewidth=2)
arrow3(ax, path[0], BLACK, label='start'); arrow3(ax, path[-1], ORANGE, label='later')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For $H = \tfrac12\hbar\omega Z$, $U(t) = \mathrm{diag}(e^{-i\omega t/2}, e^{i\omega t/2})$, so a state at polar angle $\theta$ has

$$\langle X\rangle = \sin\theta\cos\omega t, \quad \langle Y\rangle = \sin\theta\sin\omega t, \quad \langle Z\rangle = \cos\theta \tag{1}$$

The arrow turns about the field at frequency $\omega$.

## Compute

```python
plus = np.array([s, s])
for t in (0.0, np.pi / 2, np.pi):
    print(f't = {num(t, 3)}: {show(bloch(expm(-1j * t / 2 * Z) @ plus), 3)}')
```

```text
t = 0: [1 0 0]
t = 1.571: [0 1 0]
t = 3.142: [-1 0 0]
```

## Check

```python
q = bloch(expm(-1j * np.pi / 4 * Z) @ plus)
check(abs(q[0]) < 1e-12 and abs(q[1] - 1) < 1e-12, 'a quarter turn takes x to y')
check(np.abs(path[:, 2]).max() < 1e-9, 'stays in the equatorial plane')
print('precession about z')
```

```text
precession about z
```

### Answer

It turns in the equatorial plane about the field, keeping $\langle Z\rangle = 0$.

## Limits

The vector returns after $2\pi/\omega$ but the state vector returns only after $4\pi/\omega$.

## Exercises

1. A spin along $z$ in this field?
2. Frequency if the field doubles?

### Solutions

1. Nothing: it is an eigenstate.
2. Doubled.

## Summary

- A field rotates the Bloch arrow about itself.
