# 18.7 Bras, kets and outer products

**Question.** What are $\langle\phi|\psi\rangle$ and $|\psi\rangle\langle\phi|$?

**You need:** 18.6. **You get:** the notation of quantum mechanics.

## The picture

The number $\langle\phi|\psi\rangle$ is a point of the complex plane, inside the unit circle for unit vectors.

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
def showmc(A, digits=4):
    """A complex matrix, one row per line, with the columns aligned."""
    text = [[cx(x, digits) for x in row] for row in np.asarray(A)]
    width = [max(len(row[j]) for row in text) for j in range(len(text[0]))]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
s = np.sqrt(0.5)
psi = np.array([s, 1j * s])
phi = np.array([1, 0])
chi = np.array([s, s])
plt.figure(figsize=(6, 6))
circle()
z1, z2 = np.vdot(phi, psi), np.vdot(chi, psi)
arrow([z1.real, z1.imag], BLUE, label='<phi|psi>'); arrow([z2.real, z2.imag], ORANGE, label='<chi|psi>')
plt.axis('equal'); plt.xlim(-0.2, 1.2); plt.ylim(-0.2, 1.2); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

| Symbol | Object |
|---|---|
| $\lvert\psi\rangle$ | a column vector |
| $\langle\phi\rvert$ | its adjoint, a row |
| $\langle\phi\vert\psi\rangle$ | a number |
| $\lvert\psi\rangle\langle\phi\rvert$ | a matrix of rank 1 |

$$\big(|\psi\rangle\langle\phi|\big)\,|\chi\rangle = |\psi\rangle\,\langle\phi|\chi\rangle \tag{1}$$

## Compute

```python
M = np.outer(psi, phi.conj())
print(f'<phi|psi> = {cx(np.vdot(phi, psi))}')
print('|psi><phi| =\n' + showmc(M))
```

```text
<phi|psi> = 0.7071
|psi><phi| =
[  0.7071  0 ]
[ 0.7071i  0 ]
```

## Check

```python
left = M @ chi
number = np.vdot(phi, chi)
check(np.abs(left - number * psi).max() < 1e-12, 'associativity')
print('a number and a matrix')
```

```text
a number and a matrix
```

### Answer

A number, the inner product, and a rank-one matrix.

## Limits

The notation hides the dimension: keep it in mind.

## Exercises

1. $\operatorname{tr}|\psi\rangle\langle\phi|$?
2. Adjoint of $|\psi\rangle\langle\phi|$?

### Solutions

1. $\langle\phi|\psi\rangle$.
2. $|\phi\rangle\langle\psi|$.

## Summary

- Bra-ket closes to a number; ket-bra opens to a matrix.
