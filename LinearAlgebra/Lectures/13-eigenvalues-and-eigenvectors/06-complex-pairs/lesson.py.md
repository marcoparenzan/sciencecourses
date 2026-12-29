# 13.6 Complex pairs: a rotation in disguise

**Question.** What does $\begin{bmatrix}1&-2\\1&-1\end{bmatrix}$ do when repeated?

**You need:** 13.5, 8.6. **You get:** the turn hidden in a real matrix.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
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
def eig_sorted(A):
    """Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive."""
    w, v = np.linalg.eig(np.array(A))
    w, v = np.array(w, dtype=complex), np.array(v, dtype=complex)
    order = sorted(range(len(w)), key=lambda k: (-round(w[k].real, 9), -w[k].imag))
    w, v = w[order], v[:, order]
    for j in range(v.shape[1]):
        size = np.abs(v[:, j])
        lead = v[int(np.argmax(size >= size.max() - 1e-9)), j]
        v[:, j] = v[:, j] * (lead.conjugate() / abs(lead))
    return w, v
```

```python
A = np.array([[1, -2], [1, -1]])
x = np.array([2, 1])
orbit = [x]
for k in range(4):
    orbit.append(A @ orbit[-1])
plt.figure(figsize=(6, 6))
plt.plot([p[0] for p in orbit], [p[1] for p in orbit], '--', color=GRAY)
for p in orbit[:4]:
    arrow(p, BLUE)
plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.grid(True); plt.title('four steps and back')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Let $\lambda = a - bi$ ($b \ne 0$) with eigenvector $u + iv$. With $P = [u\ v]$:

$$A = P\begin{bmatrix}a&-b\\b&a\end{bmatrix}P^{-1} \tag{1}$$

In the basis $u, v$ the movement is the complex number $a + bi$: a turn by its angle and a stretch by $|\lambda|$. Here $\lambda = \pm i$, so it is a quarter turn on an ellipse.

## Compute

```python
w, V = eig_sorted(A)
pair = V[:, 1]                      # the eigenvalue with negative imaginary part
a, b = w[1].real, -w[1].imag
P = np.column_stack([pair.real, pair.imag])
C = np.array([[a, -b], [b, a]])
print(f'eigenvalues {cx(w)}')
print('P C P^-1 =\n' + showm(P @ C @ np.linalg.inv(P)))
```

```text
eigenvalues [i  -i]
P C P^-1 =
[ 1  -2 ]
[ 1  -1 ]
```

## Check

```python
check(np.abs(P @ C @ np.linalg.inv(P) - A).max() < 1e-9, 'A = P C P^-1')
check(np.linalg.norm(orbit[4] - x) == 0, 'period 4')
print('a quarter turn in a skew basis')
```

```text
a quarter turn in a skew basis
```

### Answer

It moves points around an ellipse, returning after four steps: $A^4 = I$.

## Limits

If $|\lambda| \ne 1$ the orbit is a spiral, inward or outward.

## Exercises

1. $A^2$ for this matrix?
2. What orbit has $|\lambda| < 1$?

### Solutions

1. $-I$.
2. A spiral towards the origin.

## Summary

- A complex pair is a turn and a stretch, seen in a skew basis.
