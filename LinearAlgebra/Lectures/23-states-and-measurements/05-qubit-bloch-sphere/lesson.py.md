# 23.5 The qubit and the Bloch sphere

**Question.** Where on a sphere is $\cos\frac\theta2|0\rangle + e^{i\varphi}\sin\frac\theta2|1\rangle$?

**You need:** 23.2, 18.9. **You get:** every qubit state as a direction in space.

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
s = np.sqrt(0.5)
plt.figure(figsize=(7, 6))
ax = bloch_sphere(22, -20)
for state, color, name in (([1, 0], BLACK, '|0>'), ([s, s], BLUE, '|+>'), ([s, 1j * s], ORANGE, '|i>'), ([np.cos(np.pi / 6), np.sin(np.pi / 6)], GREEN, 'θ = 60°')):
    arrow3(ax, bloch(state), color, label=name)
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Up to a phase every qubit is

$$|\psi\rangle = \cos\tfrac\theta2|0\rangle + e^{i\varphi}\sin\tfrac\theta2|1\rangle \tag{1}$$

and its point is $(\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$. **Orthogonal states are opposite points**: angles on the sphere are twice those of the vectors.

## Compute

```python
th, ph = np.pi / 3, np.pi / 4
psi = np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])
print(f'point {show(bloch(psi), 4)}')
```

```text
point [0.6124 0.6124 0.5]
```

## Check

```python
r = bloch(psi)
check(abs(r[0] - np.sin(th) * np.cos(ph)) < 1e-12 and abs(r[1] - np.sin(th) * np.sin(ph)) < 1e-12 and abs(r[2] - np.cos(th)) < 1e-12, 'spherical coordinates')
check(abs(np.linalg.norm(r) - 1) < 1e-12, 'on the sphere')
print('direction (theta, phi)')
```

```text
direction (theta, phi)
```

### Answer

At polar angle $\theta$ from $|0\rangle$ and azimuth $\varphi$.

## Limits

The picture exists for one qubit only; two need more than two spheres (25.3).

## Exercises

1. Points of $|1\rangle$ and $|-\rangle$?
2. Which states are on the equator?

### Solutions

1. South pole; $-x$.
2. Those with equal probabilities for 0 and 1.

## Summary

- A qubit is a direction in space.
