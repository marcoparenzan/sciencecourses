# 23.2 A state is a unit vector

**Question.** Are $(1,0)$ and $(-1,0)$ different states? And $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$?

**You need:** 18.1. **You get:** the first rule of quantum mechanics.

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
def bloch(state):
    """The point of the Bloch sphere of a qubit state (a vector) or of a density matrix."""
    s = np.asarray(state, dtype=complex)
    rho = s if s.ndim == 2 else np.outer(s, s.conj()) / np.vdot(s, s).real
    return np.array([2 * rho[1, 0].real, 2 * rho[1, 0].imag, (rho[0, 0] - rho[1, 1]).real])
```

```python
s = np.sqrt(0.5)
plt.figure(figsize=(6, 6))
circle()
arrow((1, 0), BLUE, label='|0>'); arrow((0, 1), ORANGE, label='|1>'); arrow((s, s), GREEN, label='|+>'); arrow((s, -s), BLACK, label='|->')
plt.axis('equal'); plt.xlim(-1.4, 1.6); plt.ylim(-1.4, 1.4); plt.legend(loc='upper right'); plt.title('states with real amplitudes')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Rule 1.** The state of a system is a unit vector $|\psi\rangle$ of a complex space:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \qquad |\alpha|^2 + |\beta|^2 = 1 \tag{1}$$

Vectors that differ only by a factor $e^{i\gamma}$ (a **global phase**) are the same state. A **relative** phase between $\alpha$ and $\beta$ matters.

A sum like (1) is called a **superposition** of $|0\rangle$ and $|1\rangle$: a linear combination (1.3). Lesson 23.11 shows why it is not the same as not knowing which of the two we have.

## Compute

```python
plus = np.array([s, s])
minus = np.array([s, -s])
turned = np.array([1j * s, 1j * s])
print(f'<+|->        = {cx(np.vdot(plus, minus))}')
print(f'|<+|i +>|^2  = {num(abs(np.vdot(plus, turned)) ** 2, 3)}')
```

```text
<+|->        = 0
|<+|i +>|^2  = 1
```

## Check

```python
check(abs(np.vdot(plus, minus)) < 1e-12, 'orthogonal: completely different')
check(abs(abs(np.vdot(plus, turned)) - 1) < 1e-12, 'a phase changes nothing')
check(np.abs(bloch(plus) - bloch(turned)).max() < 1e-12, 'same point')
print('global phase no, relative phase yes')
```

```text
global phase no, relative phase yes
```

### Answer

$(1,0)$ and $(-1,0)$ are the same state. $|+\rangle$ and $|-\rangle$ are not: they are orthogonal.

## Limits

This describes a system known as precisely as possible; partial knowledge needs 23.10.

## Exercises

1. Normalise $(1, 2i)$.
2. How many real numbers describe a qubit state?

### Solutions

1. $(1, 2i)/\sqrt5$.
2. Two: four, minus normalisation, minus phase.

## Summary

- State: unit vector up to a phase.
