# 25.5 Partial trace and reduced states

**Question.** What is the state of one qubit of a Bell pair?

**You need:** 25.4, 23.10. **You get:** how to forget a part.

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
def partial_trace(rho, a, b):
    """The density matrix of the first part (size a) of a pair, after tracing out the second (size b)."""
    return np.array([[sum(rho[i * b + k, j * b + k] for k in range(b)) for j in range(a)] for i in range(a)])
```

```python
s = np.sqrt(0.5)
plt.figure(figsize=(7, 6))
ax = bloch_sphere()
for deg, color in ((0.0, BLUE), (20.0, ORANGE), (45.0, BLACK)):
    psi = np.array([np.cos(np.radians(deg)), 0, 0, np.sin(np.radians(deg))])
    p = bloch(partial_trace(np.outer(psi, psi), 2, 2))
    ax.scatter([p[0]], [p[1]], [p[2]], s=80, color=color)
ax.set_title('one qubit of the pair, at θ = 0, 20, 45')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\rho_A = \operatorname{tr}_B\rho, \qquad (\rho_A)_{ij} = \sum_k \rho_{ik,jk} \tag{1}$$

It gives all averages of operators on A alone: $\operatorname{tr}(\rho_A M) = \operatorname{tr}(\rho\, M\otimes I)$.

## Compute

```python
bell = np.array([s, 0, 0, s])
rho_a = partial_trace(np.outer(bell, bell), 2, 2)
print('rho_A =\n' + showmc(rho_a))
print(f'purity {num(np.trace(rho_a @ rho_a).real, 2)}')
```

```text
rho_A =
[ 0.5    0 ]
[   0  0.5 ]
purity 0.5
```

## Check

```python
check(np.abs(rho_a - 0.5 * np.eye(2)).max() < 1e-12, 'I/2')
Z = np.array([[1, 0], [0, -1]])
whole = np.vdot(bell, np.kron(Z, np.eye(2)) @ bell)
check(abs(whole - np.trace(rho_a @ Z)) < 1e-12, 'same average')
print('completely unknown alone')
```

```text
completely unknown alone
```

### Answer

$I/2$, the centre of the sphere: nothing is known about it alone, although the pair is known exactly.

## Limits

The reduced states do not fix the whole: many pairs share the same $\rho_A$ and $\rho_B$.

## Exercises

1. $\rho_A$ for a product state?
2. Can an operation on B change $\rho_A$?

### Solutions

1. $|a\rangle\langle a|$, pure.
2. No, not on average.

## Summary

- A part of an entangled whole is in a mixed state.
