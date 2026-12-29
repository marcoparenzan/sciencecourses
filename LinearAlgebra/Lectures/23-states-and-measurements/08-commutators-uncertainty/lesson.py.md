# 23.8 Commutators and uncertainty

**Question.** Can a qubit have definite values of both $X$ and $Z$?

**You need:** 23.7, 14.9. **You get:** the uncertainty relation.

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
th = np.linspace(0, 360, 361)
dz = np.abs(np.sin(np.radians(th)))
dx = np.abs(np.cos(np.radians(th)))
plt.figure(figsize=(8, 4.5))
plt.plot(th, dz, color=BLUE, linewidth=2, label='ΔZ'); plt.plot(th, dx, color=ORANGE, linewidth=2, label='ΔX')
plt.plot(th, dz * dz + dx * dx, '--', color=BLACK, label='ΔZ² + ΔX²')
plt.xlabel('θ, degrees'); plt.ylim(0, 1.4); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $[A,B] = AB - BA$, for every state

$$\Delta A\,\Delta B \ge \tfrac12\,|\langle[A,B]\rangle| \tag{1}$$

It is Cauchy-Schwarz. Commuting observables share eigenvectors (14.9) and can both be definite. Here $[X, Z] = -2iY$.

## Compute

```python
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]])
C = X @ Z - Z @ X
print('XZ - ZX =\n' + showmc(C))

def mean_of(A, v):
    return np.vdot(v, A @ v).real

def delta(A, v):
    return np.sqrt(max(0, mean_of(A @ A, v) - mean_of(A, v) ** 2))
```

```text
XZ - ZX =
[ 0  -2 ]
[ 2   0 ]
```

## Check

```python
check(np.abs(C - (-2j) * Y).max() < 1e-12, '[X,Z] = -2iY')
rng = np.random.default_rng(12)
for k in range(500):
    v = rng.standard_normal(2) + 1j * rng.standard_normal(2)
    v = v / np.linalg.norm(v)
    check(delta(X, v) * delta(Z, v) >= abs(mean_of(Y, v)) - 1e-9, 'uncertainty')
print('500 random states obey the bound')
```

```text
500 random states obey the bound
```

### Answer

No: $X$ and $Z$ do not commute and share no eigenvector.

## Limits

The bound can be zero for particular states while the two observables still cannot both be definite.

## Exercises

1. A state with $\Delta X = 0$?
2. Do $Z$ and $Z^2$ commute?

### Solutions

1. $|+\rangle$.
2. Yes.

## Summary

- Uncertainty is non-commutation.
