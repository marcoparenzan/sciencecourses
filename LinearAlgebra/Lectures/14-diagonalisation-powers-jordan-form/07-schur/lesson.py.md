# 14.7 Schur's triangular form

**Question.** Can every matrix be made triangular by a rotation of the basis?

**You need:** 13.2, 10.2. **You get:** the stable cousin of the Jordan form.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
A = np.array([[5, -1], [4, 1]])
q1 = np.array([1, 2]) / np.sqrt(5)
q2 = np.array([-2, 1]) / np.sqrt(5)
plt.figure(figsize=(6, 6))
arrow(q1, BLUE, label='q1, an eigenvector'); arrow(q2, ORANGE, label='q2, at right angles')
arrow((A @ q2) / 3, '#1b9e5a', label='A q2 / 3')
circle()
plt.axis('equal'); plt.xlim(-2.5, 2); plt.ylim(-1.5, 2); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For every square $A$ there are a unitary $Q$ (orthogonal if the eigenvalues are real) and an upper triangular $T$ with

$$A = QTQ^\mathsf{T} \tag{1}$$

Proof by induction: take one unit eigenvector as $q_1$, complete it to an orthonormal basis, repeat on the rest. The diagonal of $T$ holds the eigenvalues.

## Compute

```python
Q = np.column_stack([q1, q2])
T = Q.T @ A @ Q
print('T =\n' + showm(T))
```

```text
T =
[ 3  -5 ]
[ 0   3 ]
```

## Check

```python
check(abs(T[1, 0]) < 1e-12 and abs(T[0, 0] - 3) < 1e-12 and abs(T[1, 1] - 3) < 1e-12 and abs(T[0, 1] + 5) < 1e-12, 'triangular')
print('triangular in an orthonormal basis')
```

```text
triangular in an orthonormal basis
```

### Answer

Yes, over the complex numbers. Here $T = \begin{bmatrix}3&-5\\0&3\end{bmatrix}$.

## Limits

$T$ is not unique, and it is not diagonal even when $A$ can be diagonalised by a skew basis.

## Exercises

1. What is $T$ for a symmetric $A$?
2. $\det A$ from $T$?

### Solutions

1. Diagonal (16.2).
2. The product of its diagonal.

## Summary

- An orthonormal basis always reaches triangular form.
