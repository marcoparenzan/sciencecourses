# 14.9 Maps that commute share eigenvectors

**Question.** If $AB = BA$ and $A$ has distinct eigenvalues, what are the eigenvectors of $B$?

**You need:** 14.1. **You get:** simultaneous diagonalisation.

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
A, B = np.array([[2, 1], [1, 2]]), np.array([[0, 1], [1, 0]])
s = np.sqrt(0.5)
plt.figure(figsize=(6, 6))
circle()
arrow((3 * s, 3 * s), BLUE, label='A: 3, B: 1'); arrow((s, -s), ORANGE, label='A: 1, B: -1')
plt.axis('equal'); plt.xlim(-1.5, 2.8); plt.ylim(-1.5, 2.8); plt.legend(loc='upper left'); plt.title('one basis for both')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

If $Ax = \lambda x$ and $AB = BA$, then

$$A(Bx) = B(Ax) = \lambda (Bx) \tag{1}$$

so $Bx$ is in the eigenspace of $\lambda$. When that is a line, $Bx = \mu x$: $x$ is an eigenvector of $B$ too.

## Compute

```python
S = np.column_stack([[1, 1], [1, -1]])
print('S^-1 A S =\n' + showm(np.linalg.inv(S) @ A @ S))
print('S^-1 B S =\n' + showm(np.linalg.inv(S) @ B @ S))
```

```text
S^-1 A S =
[ 3  0 ]
[ 0  1 ]
S^-1 B S =
[ 1   0 ]
[ 0  -1 ]
```

## Check

```python
check(np.all(A @ B - B @ A == 0), 'commute')
check(abs((np.linalg.inv(S) @ B @ S)[0, 1]) < 1e-12, 'diagonal together')
print('common eigenvectors')
```

```text
common eigenvectors
```

### Answer

The same ones as $A$.

## Limits

With repeated eigenvalues, one must choose the basis inside the eigenspace: $I$ commutes with everything.

## Exercises

1. Do two rotations of the plane commute?
2. Common eigenvectors of them?

### Solutions

1. Yes.
2. $(1, \mp i)$.

## Summary

- Commuting diagonalisable maps have a common eigenbasis. Quantum mechanics rests on this (23.8).
