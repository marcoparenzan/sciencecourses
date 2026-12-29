# 23.10 Density matrices: what we do not know

**Question.** Is a qubit that is $0$ or $1$ with equal chance the same as one in $|+\rangle$?

**You need:** 23.4, 18.6. **You get:** mixed states.

## The picture

Pure states are on the sphere, mixtures inside.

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
s = np.sqrt(0.5)
zero, one, plus = np.array([1, 0]), np.array([0, 1]), np.array([s, s])
pure = np.outer(plus, plus)
mixed = 0.5 * np.outer(zero, zero) + 0.5 * np.outer(one, one)
plt.figure(figsize=(7, 6))
ax = bloch_sphere()
arrow3(ax, bloch(pure), BLUE, label='|+>')
m = bloch(mixed)
ax.scatter([m[0]], [m[1]], [m[2]], s=80, color=ORANGE)
ax.legend(loc='upper left'); ax.set_title('the mixture is the centre (orange)')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With states $\psi_k$ with probabilities $p_k$:

$$\rho = \sum_k p_k |\psi_k\rangle\langle\psi_k|, \qquad \langle A\rangle = \operatorname{tr}(\rho A) \tag{1}$$

$\rho$ is Hermitian, positive, of trace 1. $\operatorname{tr}\rho^2 = 1$ exactly for pure states.

## Compute

```python
X = np.array([[0, 1], [1, 0]])
print('pure:\n' + showmc(pure) + '\nmixed:\n' + showmc(mixed))
print(f'<X>: pure {num(np.trace(pure @ X).real, 2)}, mixed {num(np.trace(mixed @ X).real, 2)}')
print(f'purity: pure {num(np.trace(pure @ pure).real, 2)}, mixed {num(np.trace(mixed @ mixed).real, 2)}')
```

```text
pure:
[ 0.5  0.5 ]
[ 0.5  0.5 ]
mixed:
[ 0.5    0 ]
[   0  0.5 ]
<X>: pure 1, mixed 0
purity: pure 1, mixed 0.5
```

## Check

```python
check(abs(np.trace(pure @ X).real - 1) < 1e-12 and abs(np.trace(mixed @ X)) < 1e-12, 'X tells them apart')
check(abs(np.trace(mixed).real - 1) < 1e-12 and abs(np.trace(mixed @ mixed).real - 0.5) < 1e-12, 'trace 1, purity 1/2')
print('superposition is not ignorance')
```

```text
superposition is not ignorance
```

### Answer

No. Both give 0 and 1 equally, but measuring $X$ is certain for $|+\rangle$ and random for the mixture.

## Limits

Different mixtures can have the same $\rho$ and are then indistinguishable.

## Exercises

1. $\rho$ for equal mixture of $|+\rangle$ and $|-\rangle$?
2. Bloch point of $\mathrm{diag}(0.8, 0.2)$?

### Solutions

1. $I/2$, the same as above.
2. $(0, 0, 0.6)$.

## Summary

- $\rho$ holds everything measurements can tell.
