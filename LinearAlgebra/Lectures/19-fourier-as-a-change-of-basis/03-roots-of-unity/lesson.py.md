# 19.3 The roots of unity as a basis

**Question.** Are the sampled waves $e^{2\pi ijk/8}$ orthogonal?

**You need:** 12.6, 18.1. **You get:** the finite Fourier basis.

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
def stems(x, y, color=BLUE):
    """A vertical line with a dot on top for each sample."""
    for a, b in zip(x, y):
        plt.plot([a, a], [0, b], color=color)
    plt.plot(x, y, 'o', color=color)
```

```python
def wave(f, n):
    return np.exp(2j * np.pi * f * np.arange(n) / n)

k8 = np.arange(8)
plt.figure(figsize=(9, 6))
for row, f in enumerate([0, 1, 2, 4]):
    plt.subplot(4, 1, row + 1)
    stems(k8, wave(f, 8).real, BLUE); plt.ylim(-1.3, 1.3); plt.title(f'frequency {f}, real part')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$w_f[k] = e^{2\pi i fk/n}, \qquad \langle w_f, w_g\rangle = n\,\delta_{fg} \tag{1}$$

because a sum of all the $n$-th roots of unity, other than all ones, is zero. So $w_f/\sqrt n$ is an orthonormal basis of $\mathbb{C}^n$.

## Compute

```python
G = np.array([[np.vdot(wave(f, 8), wave(g, 8)) for g in range(8)] for f in range(8)])
print(showmc(G, 0))
```

```text
[ 8  0  0  0  0  0  0  0 ]
[ 0  8  0  0  0  0  0  0 ]
[ 0  0  8  0  0  0  0  0 ]
[ 0  0  0  8  0  0  0  0 ]
[ 0  0  0  0  8  0  0  0 ]
[ 0  0  0  0  0  8  0  0 ]
[ 0  0  0  0  0  0  8  0 ]
[ 0  0  0  0  0  0  0  8 ]
```

## Check

```python
check(np.abs(G - 8 * np.eye(8)).max() < 1e-9, 'orthogonal')
print('eight perpendicular waves')
```

```text
eight perpendicular waves
```

### Answer

Yes: their Gram matrix is $8I$.

## Limits

Frequencies $f$ and $f + n$ give the same samples: aliasing.

## Exercises

1. Which frequency is $(1,-1,1,-1,\dots)$?
2. Conjugate of $w_1$ for $n = 8$?

### Solutions

1. $n/2$.
2. $w_7$.

## Summary

- $n$ samples, $n$ orthogonal waves.
