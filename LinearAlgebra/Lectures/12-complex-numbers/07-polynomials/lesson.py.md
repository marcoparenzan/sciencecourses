# 12.7 Polynomials and their roots

**Question.** Where are the roots of $z^3 - z^2 + z - 1$?

**You need:** 12.6. **You get:** why complex numbers make every polynomial split.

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
r = np.roots([1, -1, 1, -1])
plt.figure(figsize=(6, 6))
circle()
plt.plot(r.real, r.imag, 'o', color=BLACK, markersize=9, label='roots')
plt.axis('equal'); plt.xlim(-1.6, 1.6); plt.ylim(-1.6, 1.6); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Fundamental theorem of algebra.** A polynomial of degree $n \ge 1$ has exactly $n$ complex roots, counted with multiplicity:

$$p(z) = c\,(z - z_1)(z - z_2)\cdots(z - z_n) \tag{1}$$

If the coefficients are real, $p(\bar z) = \overline{p(z)}$: roots come in **mirror pairs**. Here $z^3 - z^2 + z - 1 = (z-1)(z^2+1)$.

## Compute

```python
print(cx(r, 3))
print(f'rebuilt coefficients: {show(np.real(np.poly(r)), 3)}')
```

```text
[i  1  -i]
rebuilt coefficients: [1 -1 1 -1]
```

## Check

```python
for z in r:
    check(abs(np.polyval([1, -1, 1, -1], z)) < 1e-9, 'root')
for z in (1, 1j, -1j):
    check(np.any(np.abs(r - z) < 1e-9), '1, i, -i')
print('three roots')
```

```text
three roots
```

### Answer

At $1$, $i$ and $-i$.

## Limits

The theorem says the roots exist, not that a formula finds them: from degree 5 they are computed numerically, often as eigenvalues (13.2).

## Exercises

1. Roots of $z^2 - 2z + 2$?
2. Can a real cubic have no real root?

### Solutions

1. $1 \pm i$.
2. No: non-real roots come in pairs.

## Summary

- Degree $n$, $n$ roots.
- Real coefficients give conjugate pairs.
