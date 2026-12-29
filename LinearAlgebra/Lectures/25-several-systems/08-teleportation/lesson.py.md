# 25.8 Teleportation

**Question.** How can the state of a qubit be moved using a shared pair and two ordinary bits?

**You need:** 25.6, 25.7. **You get:** a protocol, line by line.

## The picture

Before the correction Bob's qubit is one of four; after it, always the original.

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
psi = np.array([0.6, 0.8j])
X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
one = np.eye(2)
H = np.sqrt(0.5) * np.array([[1, 1], [1, -1]])
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
s = np.sqrt(0.5)
bell = np.array([s, 0, 0, s])
state = np.kron(np.kron(H, one), one) @ (np.kron(CNOT, one) @ np.kron(psi, bell))
bob = []
for m in range(4):
    v = state[2 * m:2 * m + 2]
    bob.append(v / np.linalg.norm(v))
plt.figure(figsize=(7, 6))
ax = bloch_sphere()
for v in bob:
    p = bloch(v)
    ax.scatter([p[0]], [p[1]], [p[2]], s=60, color=GRAY)
arrow3(ax, bloch(psi), BLUE, label='the state to move')
ax.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Alice holds $\psi$ and half of a Bell pair. After CNOT and $H$ on her two qubits,

$$\tfrac12\sum_{m_1m_2}|m_1m_2\rangle\otimes X^{m_2}Z^{m_1}|\psi\rangle \tag{1}$$

She measures, sends $m_1m_2$, Bob applies $Z^{m_1}X^{m_2}$.

## Compute

```python
def corrected(m):
    v = bob[m]
    if m & 1:
        v = X @ v
    if m & 2:
        v = Z @ v
    return v

for m in range(4):
    print(f'm = {m >> 1}{m & 1}: Bob has {cx(corrected(m), 3)}')
```

```text
m = 00: Bob has [0.6  0.8i]
m = 01: Bob has [0.6  0.8i]
m = 10: Bob has [0.6  0.8i]
m = 11: Bob has [0.6  0.8i]
```

## Check

```python
for m in range(4):
    check(abs(abs(np.vdot(psi, corrected(m))) - 1) < 1e-12, 'the original state')
print('teleported in all four cases')
```

```text
teleported in all four cases
```

### Answer

Alice measures her two qubits jointly and sends the two bits; Bob applies the matching correction.

## Limits

Nothing travels faster than the two bits, and the original is destroyed: states cannot be copied.

## Exercises

1. What has Bob before receiving the bits?
2. Why can the state not be cloned?

### Solutions

1. The mixture $I/2$.
2. Cloning would not be linear.

## Summary

- Entanglement plus two bits carries one qubit.
