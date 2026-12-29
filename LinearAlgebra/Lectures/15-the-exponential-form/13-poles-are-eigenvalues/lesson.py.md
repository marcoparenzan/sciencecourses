# 15.13 Poles are eigenvalues

**Question.** A system has the transfer function $H(s) = \dfrac{s+2}{(s+1)(s+4)}$. Where are its poles inside a matrix?

**You need:** 13.3, 14.6, 15.12. **You get:** poles as eigenvalues, eigenvectors as the modes of the motion.

## The picture

On the left the plane of the complex numbers $s$: a cross for each pole, a circle for the zero. On the right what each pole does in time, and the first state of the system.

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
t = np.linspace(0, 4, 201)
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot([-1, -4], [0, 0], 'x', color=BLUE, markersize=12, label='poles')
plt.plot([-2], [0], 'o', color=ORANGE, markersize=9, label='zero')
plt.xlim(-5, 1); plt.ylim(-2, 2); plt.grid(True); plt.legend(loc='upper left'); plt.title('the s plane')
plt.subplot(1, 2, 2)
plt.plot(t, np.exp(-t), color=BLUE, linewidth=2, label='e^-t')
plt.plot(t, np.exp(-4 * t), color=ORANGE, linewidth=2, label='e^-4t')
plt.plot(t, (4 * np.exp(-t) - np.exp(-4 * t)) / 3, '--', color=BLACK, label='x1(t)')
plt.xlabel('time'); plt.grid(True); plt.legend(loc='upper right'); plt.title('the modes')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The further left a pole is, the faster its mode dies.

## Equations

Write the system with a **state** $x$, an input $u$ and an output $y$:

$$\dot x = Ax + Bu, \qquad y = Cx + Du \tag{1}$$

With the Laplace transform and zero initial state, $sX = AX + BU$, so

$$H(s) = C(sI - A)^{-1}B + D \tag{2}$$

The inverse has $\det(sI - A)$ in the denominator: the characteristic polynomial (13.3). So a **pole** is an eigenvalue of $A$. Here

$$A = \begin{bmatrix}0&1\\-4&-5\end{bmatrix}, \quad B = \begin{bmatrix}0\\1\end{bmatrix}, \quad C = \begin{bmatrix}2&1\end{bmatrix}, \quad D = 0$$

With no input the motion is a sum of **modes** (15.6), one for each eigenvector:

$$x(t) = c_1 e^{\lambda_1 t} v_1 + c_2 e^{\lambda_2 t} v_2 \tag{3}$$

The eigenvalue says how fast a mode changes, the eigenvector says in which direction of the state it lives.

## Compute

```python
A = np.array([[0.0, 1.0], [-4.0, -5.0]])
B, C = np.array([0, 1]), np.array([2, 1])
v1, v2, x0 = np.array([1, -1]), np.array([1, -4]), np.array([1, 0])
poles = np.sort(np.linalg.eigvals(A).real)[::-1]
H1 = C @ np.linalg.solve(np.eye(2) - A, B)
# x0 = c1 v1 + c2 v2
c = np.linalg.solve(np.column_stack([v1, v2]), x0)
by_modes = c[0] * np.exp(-1) * v1 + c[1] * np.exp(-4) * v2
by_expm = expm(A) @ x0
print(f'poles = {show(poles, 4)}')
print(f'H(1)  = {num(H1)}')
print(f'x(1) from the modes: {show(by_modes, 4)}')
print(f'x(1) from e^At:      {show(by_expm, 4)}')
```

```text
poles = [-1 -4]
H(1)  = 0.3
x(1) from the modes: [0.4844 -0.4661]
x(1) from e^At:      [0.4844 -0.4661]
```

## Check

```python
check(abs(H1 - 3 / 10) < 1e-12, 'H(1) = (1+2)/((1+1)(1+4))')
check(np.abs(by_modes - by_expm).max() < 1e-12, 'modes and exponential agree')
print('the poles are the eigenvalues of A')
```

```text
the poles are the eigenvalues of A
```

### Answer

They are the eigenvalues $-1$ and $-4$ of the state matrix $A$.

| Eigenvalue of $A$ | Motion |
|---|---|
| real, negative | dies out |
| real, positive | grows |
| complex, negative real part | damped oscillation |
| purely imaginary | steady oscillation, if it is not repeated in a Jordan block (14.6) |
| complex, positive real part | growing oscillation |

## Limits

Every pole is an eigenvalue, but an eigenvalue can be missing from $H$: a mode that the input does not reach or the output does not see (15.14). A repeated eigenvalue with too few eigenvectors also gives $t e^{\lambda t}$ (14.6).

## Exercises

1. Poles for $A = \begin{bmatrix}0&1\\-1&0\end{bmatrix}$?
2. Which mode of this lesson is left after a long time?

### Solutions

1. $\pm i$: a steady oscillation.
2. The slower one, $e^{-t}$, along $v_1$.

## Summary

- Poles are eigenvalues of $A$; eigenvectors are the shapes of the modes.
