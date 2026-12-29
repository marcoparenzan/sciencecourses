# 24.1 Evolution preserves length: unitary matrices

**Question.** Why must the change of a closed quantum system be a rotation?

**You need:** 18.4, 23.3. **You get:** the fourth rule.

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
```

```python
s = np.sqrt(0.5)
U = np.array([[np.cos(0.3), -np.sin(0.3)], [np.sin(0.3), np.cos(0.3)]])
psi = np.array([1 + 0j, 0])
plt.figure(figsize=(6, 6))
circle()
for k in range(8):
    arrow((psi[0].real, psi[1].real), BLUE)
    psi = U @ psi
plt.axis('equal'); plt.xlim(-1.2, 1.2); plt.ylim(-0.3, 1.2); plt.grid(True); plt.title('eight steps, always on the circle')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Probabilities must keep adding to 1, for every state, and evolution is linear:

$$|\psi'\rangle = U|\psi\rangle, \qquad U^\dagger U = I \tag{1}$$

**Rule 4.** A closed system evolves by a unitary matrix. It is reversible: $U^{-1} = U^\dagger$.

## Compute

```python
V = np.array([[s, 1j * s], [1j * s, s]])
a = np.array([0.6, 0.8])
b = np.array([1j, 0])
print(f'|V a| = {num(np.linalg.norm(V @ a))}')
print(f'<a|b> = {cx(np.vdot(a, b))}, <Va|Vb> = {cx(np.vdot(V @ a, V @ b))}')
```

```text
|V a| = 1
<a|b> = 0.6i, <Va|Vb> = 0.6i
```

## Check

```python
check(abs(np.linalg.norm(V @ a) - 1) < 1e-12, 'length')
check(abs(np.vdot(V @ a, V @ b) - np.vdot(a, b)) < 1e-12, 'angles')
print('lengths and angles kept')
```

```text
lengths and angles kept
```

### Answer

Because probabilities must still add to 1, and linear maps that keep every length are unitary.

## Limits

Measurement is not unitary, and neither is a system that leaks into its surroundings.

## Exercises

1. Can two different states evolve into the same one?
2. Is a projector an allowed evolution?

### Solutions

1. No: $U$ is invertible.
2. No, unless it is $I$.

## Summary

- Closed systems rotate; nothing is lost.
