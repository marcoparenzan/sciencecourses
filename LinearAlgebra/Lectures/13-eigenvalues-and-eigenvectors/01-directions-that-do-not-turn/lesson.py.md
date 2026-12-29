# 13.1 Directions that do not turn

**Question.** Which arrows does $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ only stretch?

**You need:** 2.1, 7.2. **You get:** eigenvectors and eigenvalues.

## The picture

Send arrows of the unit circle through the matrix: most of them turn.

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
A = np.array([[2, 1], [1, 2]])
plt.figure(figsize=(6, 6))
circle()
for t in np.linspace(0, 2 * np.pi, 17):
    v = np.array([np.cos(t), np.sin(t)])
    w = A @ v
    plt.plot([v[0], w[0]], [v[1], w[1]], color=GRAY, linewidth=0.8)
s = np.sqrt(0.5)
arrow((3 * s, 3 * s), BLUE, label='stretched 3 times'); arrow((s, -s), ORANGE, label='unchanged')
plt.axis('equal'); plt.xlim(-3.5, 3.5); plt.ylim(-3.5, 3.5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A non-zero $x$ is an **eigenvector** with **eigenvalue** $\lambda$ when

$$Ax = \lambda x \tag{1}$$

that is $(A - \lambda I)x = 0$: $x$ is in the null space of $A - \lambda I$. So (1) has a solution exactly when

$$\det(A - \lambda I) = 0 \tag{2}$$

## Compute

```python
values, vectors = eig_sorted(A)
print(f'eigenvalues {cx(values)}')
print('eigenvectors in the columns:\n' + showmc(vectors))
```

```text
eigenvalues [3  1]
eigenvectors in the columns:
[ 0.7071   0.7071 ]
[ 0.7071  -0.7071 ]
```

## Check

```python
check(abs(values[0] - 3) < 1e-9 and abs(values[1] - 1) < 1e-9, '3 and 1')
check(np.linalg.norm(A @ [1, 1] - [3, 3]) == 0, '(1,1) is stretched by 3')
check(np.linalg.norm(A @ [1, -1] - [1, -1]) == 0, '(1,-1) is unchanged')
print('two directions that do not turn')
```

```text
two directions that do not turn
```

### Answer

The arrows along $(1,1)$, stretched 3 times, and along $(1,-1)$, left as they are.

## Limits

Eigenvectors are directions: any non-zero multiple serves. The zero vector is excluded.

## Exercises

1. Eigenvalues of $2I$?
2. If $Ax = \lambda x$, what is $A^2x$?

### Solutions

1. 2, twice; every direction.
2. $\lambda^2 x$.

## Summary

- Eigenvector: a direction the movement keeps.
- Eigenvalue: the stretch along it.
