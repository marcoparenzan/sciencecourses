# 18.1 The inner product needs a conjugate

**Question.** What is the length of the vector $(1, i)$?

**You need:** 12.4, 1.4. **You get:** lengths and angles with complex entries.

## The picture

Each entry is an arrow in its own complex plane; the squared length adds their squared moduli.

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
plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); circle(); arrow([1, 0], BLUE); plt.axis('equal'); plt.xlim(-1.3, 1.3); plt.ylim(-1.3, 1.3); plt.title('first entry: 1')
plt.subplot(1, 2, 2); circle(); arrow([0, 1], ORANGE); plt.axis('equal'); plt.xlim(-1.3, 1.3); plt.ylim(-1.3, 1.3); plt.title('second entry: i')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Without conjugate, $1^2 + i^2 = 0$: a non-zero vector of length zero. The right product is

$$\langle u, v\rangle = \sum_k \bar u_k v_k, \qquad |v|^2 = \langle v, v\rangle = \sum_k |v_k|^2 \ge 0 \tag{1}$$

It satisfies $\langle u, v\rangle = \overline{\langle v, u\rangle}$. Here the conjugate is on the **first** vector.

## Compute

```python
v = np.array([1, 1j])
w = np.array([1, -1j])
print(f'without conjugate: {cx(v[0] * v[0] + v[1] * v[1])}')
print(f'<v, v> = {cx(np.vdot(v, v))}, length {num(np.linalg.norm(v))}')
print(f'<v, w> = {cx(np.vdot(v, w))}')
```

```text
without conjugate: 0
<v, v> = 2, length 1.4142
<v, w> = 0
```

## Check

```python
check(abs(np.linalg.norm(v) - np.sqrt(2)) < 1e-12, 'sqrt 2')
check(np.vdot(v, w) == 0, 'orthogonal')
rng = np.random.default_rng(6)
a = rng.standard_normal(2) + 1j * rng.standard_normal(2)
b = rng.standard_normal(2) + 1j * rng.standard_normal(2)
check(abs(np.vdot(a, b) - np.conj(np.vdot(b, a))) < 1e-12, 'conjugate symmetry')
print('length sqrt 2')
```

```text
length sqrt 2
```

### Answer

$\sqrt2$.

## Limits

Mathematics books often conjugate the second vector instead; physics conjugates the first, as here.

## Exercises

1. $\langle iv, v\rangle$?
2. Normalise $(3, 4i)$.

### Solutions

1. $-i|v|^2$.
2. $(0.6, 0.8i)$.

## Summary

- Conjugate one side, or lengths make no sense.
