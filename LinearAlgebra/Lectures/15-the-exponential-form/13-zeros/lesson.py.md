# 15.13 Zeros are eigenvalues too

**Question.** Can a system move, pushed by an input, while its output stays exactly zero?

**You need:** 15.12, 7.6. **You get:** zeros as the places where a block matrix loses rank, and poles that cancel.

## The picture

The system of 15.12, the input $u = -2e^{-2t}$ and the initial state $(1, -2)$. The state and the input move; the output does not. Here $x_2$ (thick) and $u$ (dotted) are the same curve.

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
```

```python
from scipy.linalg import expm
t = np.linspace(0, 3, 151)
M = np.array([[0.0, 1, 0], [-4, -5, 1], [0, 0, -2]])
z0, C = np.array([1, -2, -2]), np.array([2, 1])
path = np.array([expm(s * M) @ z0 for s in t])
plt.figure(figsize=(8, 4))
plt.plot(t, path[:, 0], color=BLUE, linewidth=2, label='x1')
plt.plot(t, path[:, 1], color=ORANGE, linewidth=5, label='x2')
plt.plot(t, path[:, 2], ':', color=GREEN, linewidth=2, label='u')
plt.plot(t, path[:, :2] @ C, '--', color=BLACK, label='y')
plt.xlabel('time'); plt.grid(True); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A **zero** is an $s_0$ for which an input $u e^{s_0 t}$ and a state $x e^{s_0 t}$, not both zero, give $y = 0$. Put them in $\dot x = Ax + Bu$, $y = Cx + Du$:

$$R(s_0)\begin{bmatrix}x\\u\end{bmatrix} = 0, \qquad R(s) = \begin{bmatrix}sI - A & -B\\ C & D\end{bmatrix} \tag{1}$$

$R(s)$ is **Rosenbrock's system matrix**: a zero is where it loses rank, so it has a null space (7.6). Written $Mv = sNv$, with $M = \begin{bmatrix}A&B\\C&D\end{bmatrix}$ and $N = \begin{bmatrix}I&0\\0&0\end{bmatrix}$, it is an eigenvalue problem with a second matrix on the right.

With one input and one output and $D \neq 0$, solve $0 = Cx + Du$ for $u$: the zeros are the eigenvalues of

$$A - B D^{-1} C \tag{2}$$

## Compute

```python
A = np.array([[0.0, 1], [-4, -5]])
B = np.array([0, 1])

def R(s):
    return np.array([[s, -1, 0], [4, s + 5, -1], [2, 1, 0]])

y = np.abs(path[:, :2] @ C).max()
print(f'det R(0)  = {num(np.linalg.det(R(0)))}')
print(f'det R(-2) = {num(abs(np.linalg.det(R(-2))))}')
print(f'output stays at zero: {bool(y < 1e-12)}')
# the same system with D = 1
with_d = np.sort(np.linalg.eigvals(np.array([[0.0, 1], [-6, -6]])).real)[::-1]
print(f'zeros with D = 1: {show(with_d, 4)}')
# another output, C = [1 1]: one pole disappears
other = np.array([1, 1]) @ np.linalg.solve(np.eye(2) - A, B)
print(f'C = [1 1]: C v1 = {num(np.array([1, 1]) @ np.array([1, -1]))}, H(1) = {num(other)}')
```

```text
det R(0)  = 2
det R(-2) = 0
output stays at zero: True
zeros with D = 1: [-1.2679 -4.7321]
C = [1 1]: C v1 = 0, H(1) = 0.2
```

## Check

```python
check(abs(np.linalg.det(R(-2))) < 1e-12 and y < 1e-12, 's = -2 is a zero')
check(np.abs(with_d ** 2 + 6 * with_d + 6).max() < 1e-10, 'zeros of s^2 + 6s + 6')
check(abs(other - 1 / 5) < 1e-12, 'H(s) = 1/(s+4)')
print('zeros are where the block matrix loses rank')
```

```text
zeros are where the block matrix loses rank
```

### Answer

Yes: at a zero. Here $s_0 = -2$, with the input and the state in the null space of $R(-2)$.

With $C = \begin{bmatrix}1&1\end{bmatrix}$ the zero sits at $-1$, on a pole. The eigenvector $v_1 = (1,-1)$ has $Cv_1 = 0$: the output cannot see that mode, and $H(s) = 1/(s+4)$ has one pole although $A$ has two eigenvalues.

## Limits

Poles depend only on $A$; zeros depend on $A$, $B$, $C$ and $D$. The poles of $H$ are all the eigenvalues of $A$ only when every mode is reached by the input and seen by the output (a **minimal** system).

## Exercises

1. Which $u$ and $x$ go with the zero if the input is twice as large?
2. Zeros when $D = 0$, $C = \begin{bmatrix}1&0\end{bmatrix}$?

### Solutions

1. Twice the state: the null space is a line.
2. None: $\det R(s) = 1$ for every $s$.

## Summary

- Zeros are where $R(s)$ loses rank: an input that the output does not show.
