# 18.6 Projectors and the resolution of the identity

**Question.** What do the projectors of an orthonormal basis add up to?

**You need:** 18.1, 9.5. **You get:** the identity in pieces.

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
def showmc(A, digits=4):
    """A complex matrix, one row per line, with the columns aligned."""
    text = [[cx(x, digits) for x in row] for row in np.asarray(A)]
    width = [max(len(row[j]) for row in text) for j in range(len(text[0]))]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
q1, q2, v = np.array([0.8, 0.6]), np.array([-0.6, 0.8]), np.array([1, 1.5])
p1 = (q1 @ v) * q1
p2 = (q2 @ v) * q2
plt.figure(figsize=(6, 6))
arrow(v, BLACK, label='v'); arrow(p1, BLUE, label='P1 v'); arrow(p2, ORANGE, label='P2 v')
plt.plot([p1[0], v[0], p2[0]], [p1[1], v[1], p2[1]], '--', color=GRAY)
plt.axis('equal'); plt.xlim(-1, 2.2); plt.ylim(-0.5, 2); plt.grid(True); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For an orthonormal basis $u_k$, $P_k = u_ku_k^\dagger$ satisfies

$$P_k^2 = P_k = P_k^\dagger, \quad P_jP_k = 0\ (j \ne k), \quad \sum_k P_k = I \tag{1}$$

and for normal $A$, $A = \sum_k \lambda_k P_k$.

## Compute

```python
s = np.sqrt(0.5)
a = np.array([s, 1j * s])
b = np.array([s, -1j * s])
Pa = np.outer(a, a.conj())
Pb = np.outer(b, b.conj())
print('Pa =\n' + showmc(Pa) + '\nPb =\n' + showmc(Pb))
print('Pa + Pb =\n' + showmc(Pa + Pb))
```

```text
Pa =
[  0.5  -0.5i ]
[ 0.5i    0.5 ]
Pb =
[   0.5  0.5i ]
[ -0.5i   0.5 ]
Pa + Pb =
[ 1  0 ]
[ 0  1 ]
```

## Check

```python
def zero(M):
    return np.abs(M).max() < 1e-12

check(zero(Pa + Pb - np.eye(2)), 'sum is I')
check(zero(Pa @ Pb) and zero(Pa @ Pa - Pa), 'projectors')
print('resolution of the identity')
```

```text
resolution of the identity
```

### Answer

The identity.

## Limits

For a basis that is not orthonormal the outer products do not add to $I$.

## Exercises

1. $\operatorname{tr}P_k$?
2. Is $P_1 + P_2$ a projector?

### Solutions

1. 1.
2. Yes, because $P_1P_2 = 0$.

## Summary

- $\sum u_ku_k^\dagger = I$: split, act on each piece, add.
