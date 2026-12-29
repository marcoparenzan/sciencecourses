# 13.5 Rotations have no real eigenvectors

**Question.** Can a turn by $90^\circ$ keep any direction?

**You need:** 13.2, 12.1. **You get:** complex eigenvalues.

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
def showmc(A, digits=4):
    """A complex matrix, one row per line, with the columns aligned."""
    text = [[cx(x, digits) for x in row] for row in np.asarray(A)]
    width = [max(len(row[j]) for row in text) for j in range(len(text[0]))]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
J = np.array([[0, -1], [1, 0]])
plt.figure(figsize=(6, 6))
circle()
for t in np.linspace(0.2, 2 * np.pi + 0.2, 7)[:6]:
    v = np.array([np.cos(t), np.sin(t)])
    arrow(v, BLUE); arrow(J @ v, ORANGE)
plt.axis('equal'); plt.xlim(-1.4, 1.4); plt.ylim(-1.4, 1.4); plt.title('every arrow turns')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For the turn by $\theta$, $\det(R - \lambda I) = \lambda^2 - 2\lambda\cos\theta + 1$, with roots

$$\lambda = \cos\theta \pm i\sin\theta \tag{1}$$

The eigenvectors are complex: for $J$, $(1, -i)$ with $i$ and $(1, i)$ with $-i$. In three dimensions a rotation has one real eigenvector: its **axis**, with $\lambda = 1$.

## Compute

```python
w, v = eig_sorted(J)
print(f'eigenvalues {cx(w)}')
print(showmc(v))
turn3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
print(f'a turn of space: {cx(eig_sorted(turn3)[0], 3)}')
```

```text
eigenvalues [i  -i]
[   0.7071   0.7071 ]
[ -0.7071i  0.7071i ]
a turn of space: [1  -0.5+0.866i  -0.5-0.866i]
```

## Check

```python
x = np.array([1, -1j])
check(np.abs(J @ x - 1j * x).max() < 1e-12, 'J x = i x')
check(np.array_equal(turn3 @ [1, 1, 1], [1, 1, 1]), 'axis (1,1,1)')
print('no real direction in the plane; an axis in space')
```

```text
no real direction in the plane; an axis in space
```

### Answer

No real one, unless the turn is by $0^\circ$ or $180^\circ$. The eigenvalues are $\pm i$.

## Limits

A complex eigenvector is not an arrow of the plane; 13.6 says what it describes.

## Exercises

1. Eigenvalues of a turn by $180^\circ$?
2. $|\lambda|$ for any rotation?

### Solutions

1. $-1$ twice.
2. 1: lengths are kept.

## Summary

- Rotation eigenvalues are $e^{\pm i\theta}$.
- A rotation of space keeps its axis.
