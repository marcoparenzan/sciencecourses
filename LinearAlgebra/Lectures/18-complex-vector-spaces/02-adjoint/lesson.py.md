# 18.2 The adjoint

**Question.** Which matrix moves $A$ from one side of the inner product to the other?

**You need:** 18.1, 5.5. **You get:** $A^\dagger$.

## The picture

For $1\times1$ it is the conjugate: the mirror image.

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
a = 1 + 2j
plt.figure(figsize=(6, 6))
arrow([a.real, a.imag], BLUE, label='a'); arrow([a.real, -a.imag], ORANGE, label='adjoint of a')
plt.plot([-1, 3], [0, 0], color=GRAY)
plt.axis('equal'); plt.xlim(-1, 3); plt.ylim(-2.5, 2.5); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A^\dagger = \bar A^\mathsf{T}, \qquad \langle u, Av\rangle = \langle A^\dagger u, v\rangle \tag{1}$$

$$(AB)^\dagger = B^\dagger A^\dagger, \qquad (A^\dagger)^\dagger = A \tag{2}$$

## Compute

```python
A = np.array([[1 + 2j, 3], [1j, 4 - 1j]])
print('A =\n' + showmc(A))
print('adjoint =\n' + showmc(A.conj().T))
```

```text
A =
[ 1+2i    3 ]
[    i  4-i ]
adjoint =
[ 1-2i   -i ]
[    3  4+i ]
```

## Check

```python
u = np.array([1, 1j])
v = np.array([2 - 1j, 3])
left = np.vdot(u, A @ v)
right = np.vdot(A.conj().T @ u, v)
print(f'{cx(left)} and {cx(right)}')
check(abs(left - right) < 1e-12, 'moves across')
```

```text
12-10i and 12-10i
```

### Answer

The conjugate transpose $A^\dagger$.

## Limits

In other inner products (9.8) the adjoint is a different matrix.

## Exercises

1. Adjoint of $iI$?
2. Is $A^\dagger A$ Hermitian?

### Solutions

1. $-iI$.
2. Yes.

## Summary

- The adjoint is transpose plus conjugate.
